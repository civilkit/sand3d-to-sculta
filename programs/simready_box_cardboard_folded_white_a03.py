# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_white_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_white_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_white_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel_stack():
    panels = s3d.at(layered_panels(), x=-6, y=3, z=0)
    return s3d.assembly("panel_stack", panels)


def layered_panels(w=887, d=666, h=104, slot_length=239, slot_width=8, slot_y=69, layers=6, groove=1, inset=1.5):
    panel = s3d.box("stack", w=w, d=d, h=h)
    slot = s3d.at(s3d.box("edge_slot", w=slot_length, d=slot_width, h=h+groove*2), x=(w-slot_length)/2, y=slot_y, z=-groove)
    opposite = s3d.transform(s3d.copy(slot), mirror="x")
    panel = s3d.cut(panel, slot, opposite)
    for level in range(1, layers):
        outer = s3d.box("division", w=w+groove*2, d=d+groove*2, h=groove)
        inner = s3d.at(s3d.box("division_core", w=w-inset*2, d=d-inset*2, h=groove*3), z=-groove)
        band = s3d.cut(outer, inner)
        band = s3d.at(band, z=h*level/layers-groove/2)
        panel = s3d.cut(panel, band)
    s3d.material(panel, "plastic", color="#858585", roughness=0.8)
    return s3d.group("layered_panels", panel)
