# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cuttingBoard_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cuttingBoard_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cuttingBoard_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    slab_placed = s3d.at(slab(), x=-2.857)
    return s3d.assembly("panel", slab_placed)


def slab(w=16, d=220, h=380, corner=33, edge=1.5, inset=12, groove=2, depth=2):
    plate = s3d.extrude("panel_body", s3d.rect(w=d, d=h, r=corner), h=w)
    plate = s3d.fillet(plate, r=edge, edges="top bottom")
    outer = s3d.extrude("channel", s3d.rect(w=d-2*inset, d=h-2*inset, r=corner-inset), h=depth*2)
    inner = s3d.extrude("channel_core", s3d.rect(w=d-2*(inset+groove), d=h-2*(inset+groove), r=corner-inset-groove), h=depth*3)
    outer = s3d.cut(outer, inner)
    outer = s3d.at(outer, z=w-depth)
    plate = s3d.cut(plate, outer)
    plate = s3d.at(plate, x=-w/2, z=h/2, rx=90, rz=90)
    s3d.material(plate, kind="plastic", color="#858585", roughness=0.55)
    return s3d.group("slab_group", plate)
