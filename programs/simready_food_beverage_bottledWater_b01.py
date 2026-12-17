# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=1)
    return s3d.assembly("bottle", body)


def bottle_body(h=229.5, cap_z=229.3):
    outline = s3d.poly([(0, 0), (29, 0), s3d.spline([(29, 0), (33, 5), (34, 14), (32, 39), (30, 75), (32, 104), (34, 121)]), (34, 123), (33.4, 125), (33.4, 173), s3d.spline([(33.4, 173), (25, 191), (17, 208), (12, 223)]), (12, h), (0, h)])
    body = s3d.revolve("bottle_shell", outline)
    s3d.material(body, kind="plastic", color="#258747")
    lid = s3d.at(cap(), z=cap_z)
    return s3d.group("bottle_body", body, lid)


def cap(d=29, h=16, edge=0.8):
    lid = s3d.cylinder("cap", d=d, h=h)
    s3d.fillet(lid, r=edge)
    s3d.material(lid, kind="plastic", color="#eeeeea")
    return s3d.group("cap", lid)
