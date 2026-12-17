# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_antifreeze_diesel_engine_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_antifreeze_diesel_engine_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_antifreeze_diesel_engine_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body_placed = s3d.at(body(), x=0, y=0, z=0)
    cap_placed = s3d.at(cap(), x=-8, y=28, z=190)
    return s3d.assembly("canister", body_placed, cap_placed)


def body(w=65, d=107.5, h=192, r=11, edge=0.7):
    solid = s3d.extrude("body", s3d.rect(w=w, d=d, r=r), h=h)
    solid = s3d.fillet(solid, r=edge, edges="top bottom")
    s3d.material(solid, kind="painted_metal", color="#6b7467")
    return s3d.group("body_group", solid)


def cap(d=32, h=19.2, collar_d=34, collar_h=2, neck_d=28, neck_h=4, edge=0.7):
    collar = s3d.cylinder("collar", d=collar_d, h=collar_h)
    neck = s3d.cylinder("neck", d=neck_d, h=neck_h)
    lid = s3d.at(s3d.cylinder("lid", d=d, h=h-neck_h), z=neck_h)
    lid = s3d.fillet(lid, r=edge, edges="top")
    solid = s3d.join(collar, neck, lid)
    s3d.material(solid, kind="plastic", color="#30332e")
    return s3d.group("cap_group", solid)
