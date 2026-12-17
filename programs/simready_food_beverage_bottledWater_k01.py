# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_k01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_k01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_k01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    lid = s3d.at(cap(), z=241)
    return s3d.assembly("bottle", body, lid)


def bottle_body(r=44, neck=19, h=242, groove=41, lip=23):
    profile = s3d.poly([(0, 0), (33, 0), (38, 3), (41, 8), (r, 24), (groove, 29), (r, 34), (r, 140), (groove + 1, 145), (r, 152), s3d.spline([(r, 152), (41, 178), (35, 197), (23, 220), (neck, 238)]), (neck + 1, 239), (lip, 239), (lip, h - 1), (21, h), (0, h)])
    body = s3d.revolve("bottle_body", profile)
    s3d.material(body, "plastic", color="#e5e8df", roughness=0.35)
    return s3d.group("bottle_body", body)


def cap(d=42, h=20.9, edge=0.7):
    lid = s3d.cylinder("cap", d=d, h=h)
    s3d.fillet(lid, r=edge)
    s3d.material(lid, "plastic", color="#284a38", roughness=0.35)
    return s3d.group("cap", lid)
