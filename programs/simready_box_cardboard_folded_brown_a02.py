# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_brown_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_brown_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_brown_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet_stack():
    stack = s3d.at(stacked_sheets(), x=-5, y=3)
    return s3d.assembly("sheet_stack", stack)


def stacked_sheets(w=883, d=664, h=104, slot_l=235, slot_w=7, slot_y=-68, layers=8, seam=1, inset=2):
    stack = s3d.box("sheets", w=w, d=d, h=h)
    notch = s3d.box("slot_tool", w=slot_l, d=slot_w, h=h+inset)
    notch = s3d.at(notch, x=-(w-slot_l)/2, y=slot_y, z=-seam)
    other = s3d.transform(s3d.copy(notch), mirror="x")
    stack = s3d.cut(stack, notch, other)
    for i in range(1, layers):
        outer = s3d.box("seam_tool", w=w+inset, d=d+inset, h=seam)
        inner = s3d.at(s3d.box("seam_core", w=w-inset*2, d=d-inset*2, h=seam*3), z=-seam)
        band = s3d.cut(outer, inner)
        stack = s3d.cut(stack, s3d.at(band, z=i*h/layers))
    s3d.material(stack, kind="plastic", color="#777777", roughness=0.8)
    return s3d.group("stacked_sheets", stack)
