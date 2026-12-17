# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_eggplant_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_eggplant_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_eggplant_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def eggplant():
    fruit = s3d.at(body(), x=0, y=0, z=0)
    return s3d.assembly("eggplant", fruit)


def body(ratio=1.02, tip_y=132, tip_z=59, shoulder_y=-91, shoulder_w=36, shoulder_z=51):
    sections = [(tip_y, 1, tip_z), (126, 52, 59), (115, 81, 62), (100, 96, 61), (74, 105, 57), (46, 102, 52), (23, 94, 48), (3, 84, 45), (-53, 67, 50), (-80, 60, 50), (shoulder_y, shoulder_w, shoulder_z), (-99, 15, 56)]
    skin = s3d.loft("fruit", *[s3d.station(z=-pos, w=width, d=width*ratio, y=center) for pos, width, center in sections])
    skin = s3d.at(skin, rx=90)
    s3d.material(skin, "glossy_plastic", color="#301338", roughness=0.3)
    stem = s3d.at(stalk(), y=-130, z=57)
    return s3d.group("body", skin, stem)


def stalk(length=34, base_d=18, tip_d=8, rise=7, middle_d=13):
    stem = s3d.loft("stalk", s3d.station(z=0, w=tip_d, d=tip_d, y=-rise), s3d.station(z=length/2, w=middle_d, d=middle_d, y=-rise/2), s3d.station(z=length, w=base_d, d=base_d))
    stem = s3d.at(stem, rx=-90)
    s3d.material(stem, "plastic", color="#56723a", roughness=0.65)
    return s3d.group("stalk", stem)