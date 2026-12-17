# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_orange_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_orange_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_orange_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def apple():
    fruit = s3d.at(fruit_body(), x=-2, y=0.7, z=0.1)
    stalk = s3d.at(stem(), x=5.4, y=-3, z=63)
    return s3d.assembly("apple", fruit, stalk)


def fruit_body(w=75.46, d=74.98, h=67):
    sections = []
    for z, width in [(0, 13), (1, 29), (5, 46), (8, 57), (13, 65), (19, 71), (33, w), (46, 71), (52, 66), (57, 57), (61, 47)]:
        sections.append(s3d.station(z=z, w=width, d=width*d/w))
    sections.append(s3d.station(z=65, w=28, d=28*d/w, x=-3, y=4))
    sections.append(s3d.station(z=h, w=12, d=12*d/w, x=-6, y=5))
    sections.append(s3d.station(z=64, w=1, d=1, x=7, y=-3))
    body = s3d.loft("apple_skin", *sections)
    s3d.material(body, "glossy_plastic", color="#b93a25", roughness=0.35)
    return s3d.group("fruit_body", body)


def stem(w=2.4, d=2.2, h=9.8):
    stalk = s3d.loft("stalk", s3d.station(z=0, w=w, d=d), s3d.station(z=h/2, w=w, d=d, x=0.6), s3d.station(z=h, w=w*0.8, d=d*0.8, x=-0.3))
    s3d.material(stalk, "wood" if False else "walnut", color="#60402a")
    return s3d.group("stem", stalk)
