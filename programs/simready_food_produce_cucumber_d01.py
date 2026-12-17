# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_cucumber_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_cucumber_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_cucumber_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bean():
    placed = s3d.at(capsule(), x=0, y=0, z=0)
    return s3d.assembly("bean", placed)


def capsule(end=0.2):
    sections = []
    for y, diameter, x, height in [(-75.1,end,-2,33),(-70,28,-2,33),(-60,42,-1,32),(-42,46.5,0,29),(-10,45,2,23),(25,42,2,22),(55,39,0,24),(69,28,-1,25),(75,end,-1,26)]:
        sections.append(s3d.station(z=-y, w=diameter, d=diameter, x=x, y=height))
    solid = s3d.loft("skin", *reversed(sections))
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "rubber", color="#737373")
    return s3d.group("capsule", solid)
