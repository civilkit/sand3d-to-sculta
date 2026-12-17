# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def potato():
    placed = s3d.at(body(), x=0, y=0, z=0)
    return s3d.assembly("potato", placed)


def body(end=53.95, tip=50.75):
    sections = []
    for length, diameter, height in [(-tip, 1, 38), (-48, 25, 38), (-38, 54, 37), (-26, 68, 37), (-16, 72, 37), (0, 71, 36), (19, 65, 34), (32, 58, 33), (39, 52, 32), (46, 42, 32), (53, 14, 33), (end, 1, 33)]:
        sections.append(s3d.station(z=length, w=diameter, d=diameter, y=height))
    skin = s3d.loft("skin", *sections)
    skin = s3d.at(skin, rx=90)
    s3d.material(skin, "plastic", color="#ab8c59", roughness=0.85)
    return s3d.group("body", skin)