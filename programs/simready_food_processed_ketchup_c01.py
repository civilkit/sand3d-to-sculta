# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_ketchup_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_ketchup_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_ketchup_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def squeeze_bottle():
    body_placed = s3d.at(body(), z=0)
    cap_placed = s3d.at(cap(), z=159.5)
    return s3d.assembly("squeeze_bottle", body_placed, cap_placed)


def body(d=54.9, h=162, rim_r=1.4):
    solid = s3d.cylinder("body", d=d, h=h)
    s3d.fillet(solid, r=rim_r, edges="top")
    s3d.fillet(solid, r=rim_r, edges="bottom")
    s3d.material(solid, "plastic", color="#eee7d5")
    return s3d.group("body_group", solid)


def cap(d=46.5, h=17, edge_r=0.7):
    solid = s3d.cylinder("cap", d=d, h=h)
    s3d.fillet(solid, r=edge_r, edges="top")
    s3d.material(solid, "plastic", color="#eee7d5")
    nozzle_placed = s3d.at(nozzle(), z=h-0.5)
    return s3d.group("cap_group", solid, nozzle_placed)


def nozzle(d=12, tip_d=3.2, h=32.8, tip_r=1.1):
    solid = s3d.cone("nozzle", d=d, d2=tip_d, h=h)
    s3d.fillet(solid, r=tip_r, edges="top")
    s3d.material(solid, "plastic", color="#eee7d5")
    return s3d.group("nozzle_group", solid)
