# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_ketchup_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_ketchup_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_ketchup_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def squeeze_bottle():
    body = s3d.at(bottle_body(), x=-0.5, z=0.3)
    top = s3d.at(shoulder(), z=167)
    return s3d.assembly("squeeze_bottle", body, top)


def bottle_body(d=77.5, h=168, bevel=1):
    solid = s3d.cylinder("reservoir", d=d, h=h)
    solid = s3d.fillet(solid, r=bevel, edges="bottom")
    s3d.material(solid, kind="plastic", color="#eeeeea")
    return s3d.group("bottle_body", solid)


def shoulder(d=79.8, neck_d=36, h=35, rim_h=15, rim_bevel=1):
    solid = s3d.revolve("shoulder", s3d.poly([(0, 0), (d/2-rim_bevel, 0), (d/2, rim_bevel), (d/2, rim_h), (d/2-rim_bevel, rim_h+rim_bevel), (neck_d/2, h), (0, h)]))
    s3d.material(solid, kind="plastic", color="#eeeeea")
    tip = s3d.at(nozzle(), z=h-0.5)
    return s3d.group("shoulder", solid, tip)


def nozzle(d=36, h=38.8, collar_h=8, upper_d=33, base_d=16, tip_d=1.5):
    solid = s3d.revolve("nozzle", s3d.poly([(0, 0), (d/2, 0), (d/2, collar_h/3), (upper_d/2, collar_h), (base_d/2+1, collar_h), (base_d/2, collar_h+1), (tip_d/2, h), (0, h)]))
    s3d.material(solid, kind="plastic", color="#eeeeea")
    return s3d.group("nozzle", solid)
