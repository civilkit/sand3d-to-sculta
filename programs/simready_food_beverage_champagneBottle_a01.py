# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_champagneBottle_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_champagneBottle_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_champagneBottle_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    collar = s3d.at(mouth_collar(), z=262)
    return s3d.assembly("bottle", body, collar)


def bottle_body(h=266, base_r=32, neck_r=16):
    profile = s3d.poly([(0, 0), (base_r, 0), s3d.spline([(base_r, 0), (35, 1), (37, 5), (38, 50), (40, 120), (41, 151), (40, 165), (36, 179), (25, 203), (19, 219), (17, 237), (neck_r, 255), (neck_r, h)]), (0, h)])
    body = s3d.revolve("glass_body", profile)
    s3d.material(body, "glass", color="#28402b", roughness=0.24)
    return s3d.group("bottle_body", body)


def mouth_collar(h=21.3, r=17, neck_r=16, inset_r=10, inset_depth=2.3):
    profile = s3d.poly([(0, 0), (neck_r, 0), (neck_r, 4), (r, 6), (r, 15), s3d.spline([(r, 15), (r-1, 17), (r-3, h-1), (r-4, h), (inset_r+2, h), (inset_r, h-inset_depth)]), (0, h-inset_depth)])
    collar = s3d.revolve("mouth_rim", profile)
    s3d.material(collar, "painted_metal", color="#343b32", roughness=0.35)
    return s3d.group("mouth_collar", collar)
