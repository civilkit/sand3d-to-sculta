# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_ginBottle_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_ginBottle_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_ginBottle_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body_placed = s3d.at(body(), x=-0.2, y=0.6, z=-0.9)
    neck_placed = s3d.at(neck(), x=-0.2, y=0.6, z=90)
    return s3d.assembly("bottle", body_placed, neck_placed)


def body(h=94, foot_r=31, belly_r=31.45):
    outline = s3d.poly([(0, 0), (24, 0), s3d.spline([(24, 0), (29, 1), (foot_r, 3), (foot_r, 6), (28, 17), (27.6, 26), (29, 43), (belly_r, 62), (31, 70), (29, 76), (25, 81), (19, 86), (13, 91), (10, h)]), (0, h)])
    solid = s3d.revolve("body", outline)
    s3d.material(solid, "glass", color="#526b42", roughness=0.27)
    return s3d.group("body_group", solid)


def neck(h=73, base_r=13, stem_r=7, tip_r=6.2):
    outline = s3d.poly([(0, 0), (base_r, 0), s3d.spline([(base_r, 0), (10, 4), (9.7, 8), (11, 19), (10, 26), (8, 37), (stem_r, 47), (stem_r, 61), (7.6, 63), (7.3, 65), (tip_r, 67)]), (tip_r, h), (0, h)])
    solid = s3d.revolve("neck", outline)
    s3d.material(solid, "glass", color="#526b42", roughness=0.27)
    return s3d.group("neck_group", solid)
