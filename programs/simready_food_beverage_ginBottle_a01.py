# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_ginBottle_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_ginBottle_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_ginBottle_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body_placed = s3d.at(body(), x=2.6, y=0)
    stopper_placed = s3d.at(stopper(), x=2.6, y=0, z=186)
    return s3d.assembly("bottle", body_placed, stopper_placed)


def body(r=54.6, h=188, neck_r=12.5):
    outline = s3d.poly([(0, 8), s3d.spline([(0, 8), (25, 5), (42, 0), (50, 3), (r, 12)]), (r, 129), s3d.spline([(r, 129), (52, 140), (44, 151), (32, 158), (21, 163), (15, 171), (neck_r, 180), (neck_r, h)]), (0, h)])
    solid = s3d.revolve("bottle_body", outline)
    s3d.material(solid, "painted_metal", color="#777b7c")
    return s3d.group("body_group", solid)


def stopper(r=19.5, h=28.4, stub_r=13):
    outline = s3d.poly([(0, 0), (12, 0), s3d.spline([(12, 0), (17, 3), (r, 6), (r, 10), (17, 13), (stub_r, 14)]), (stub_r, 20), s3d.spline([(stub_r, 20), (11, 26), (7, h), (0, h)])])
    solid = s3d.revolve("neck_stopper", outline)
    s3d.material(solid, "painted_metal", color="#777b7c")
    return s3d.group("stopper_group", solid)
