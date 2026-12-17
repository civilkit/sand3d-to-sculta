# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_apple_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_apple_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_apple_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def apple():
    body = s3d.at(apple_body(), x=-0.17, y=-0.27, z=0.1)
    return s3d.assembly("apple", body)


def apple_body(bottom_dimple=5, foot_r=7, foot_z=1, heel_r=13, heel_z=2, lower_r=23, lower_z=11, belly_r=30, belly_z=21, widest_r=34, widest_z=32, shoulder_z=42, upper_r=32, upper_z=50, crown_r=27, crown_z=57, rim_r=20, rim_z=63, crest_r=15, crest_z=64, inner_r=10, inner_z=62, hollow_r=4, hollow_z=58, hollow_floor=56):
    axis = 0
    contour = [(axis, bottom_dimple), (foot_r, foot_z), (heel_r, heel_z), (lower_r, lower_z), (belly_r, belly_z), (widest_r, widest_z), (widest_r, shoulder_z), (upper_r, upper_z), (crown_r, crown_z), (rim_r, rim_z), (crest_r, crest_z), (inner_r, inner_z), (hollow_r, hollow_z), (axis, hollow_floor)]
    outline = s3d.poly([contour[0], s3d.spline(contour), contour[0]])
    body = s3d.revolve("apple_skin", outline)
    s3d.material(body, "glossy_plastic", color="#b52b20", roughness=0.3)
    stalk = s3d.at(stem(), x=0.17, y=0.27, z=54.8)
    return s3d.group("apple_body", body, stalk)


def stem(d=2.2, h=15.1, lean=0.9):
    stalk = s3d.loft("stalk", s3d.station(z=0, w=d, d=d), s3d.station(z=h-d/2, w=d*0.85, d=d*0.85, x=lean))
    tip = s3d.at(s3d.sphere("tip", d=d*0.85), x=lean, z=h-d)
    stalk = s3d.join(stalk, tip)
    s3d.material(stalk, "walnut", color="#68432b")
    return s3d.group("stem", stalk)