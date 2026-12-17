# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_whiskyBottle_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_whiskyBottle_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_whiskyBottle_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    collar = s3d.at(neck_collar(), z=166)
    return s3d.assembly("bottle", body, collar)


def bottle_body(w=90, h=167, n=2.6, turn=3):
    sections = [(0, 75), (2, 82), (5, 86), (10, 89), (20, w), (118, w), (125, 89.5), (130, 88), (135, 84), (141, 77), (151, 61), (163, 40), (h, 33)]
    solid = s3d.loft("body", *[s3d.station(z=z, w=size, d=size, n=n) for z, size in sections])
    solid = s3d.at(solid, rz=turn)
    s3d.material(solid, "glass", color="#354826", roughness=0.28)
    return s3d.group("bottle_body", solid)


def neck_collar(w=35.5, h=16.5, neck_w=31, n=2.6):
    solid = s3d.loft("collar", s3d.station(z=0, w=w, d=w, n=n), s3d.station(z=4, w=w, d=w, n=n), s3d.station(z=8, w=neck_w, d=neck_w, n=n), s3d.station(z=h, w=neck_w, d=neck_w, n=n))
    s3d.material(solid, "glass", color="#354826", roughness=0.28)
    cylindrical_top_placed = s3d.at(cylindrical_top(), z=16)
    return s3d.group("neck_collar", solid, cylindrical_top_placed)


def cylindrical_top(w=34, h=42.3, end_w=33, n=2.6):
    solid = s3d.loft("closure", s3d.station(z=0, w=w, d=w, n=n), s3d.station(z=h, w=end_w, d=end_w, n=n))
    s3d.material(solid, "plastic", color="#252522", roughness=0.4)
    return s3d.group("cylindrical_top", solid)
