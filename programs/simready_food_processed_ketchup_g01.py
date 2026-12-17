# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_ketchup_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_ketchup_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_ketchup_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def squeeze_bottle():
    body = s3d.at(bottle_body(), z=0)
    lid = s3d.at(cap(), z=155)
    return s3d.assembly("squeeze_bottle", body, lid)


def bottle_body(d=53, h=158, bottom_r=1.5, rim_d=48, shoulder_z=153):
    solid = s3d.revolve("bottle_body", [(0, 0), (d/2-bottom_r, 0), (d/2, bottom_r), (d/2, shoulder_z), (rim_d/2, h), (0, h)])
    s3d.material(solid, "plastic", color="#ecece5")
    return s3d.group("bottle_body_group", solid)


def cap(d=49, top_d=44, h=16, lip_h=3):
    solid = s3d.revolve("cap", [(0, 0), (d/2, 0), (d/2, lip_h/2), ((d-2)/2, lip_h), ((top_d+2)/2, lip_h), (top_d/2, h), (0, h)])
    s3d.material(solid, "plastic", color="#f4f1e5")
    tip = s3d.at(nozzle(), z=h-0.2)
    return s3d.group("cap_group", solid, tip)


def nozzle(d=18, collar_h=4, root_d=12, tip_d=2.6, h=35.6):
    solid = s3d.revolve("nozzle", [(0, 0), (d/2, 0), (d/2, collar_h/4), ((d-2)/2, collar_h), (root_d/2, collar_h), (tip_d/2, h), (0, h)])
    s3d.material(solid, "plastic", color="#f4f1e5")
    return s3d.group("nozzle_group", solid)
