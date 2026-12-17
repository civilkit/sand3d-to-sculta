# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_eggplant_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_eggplant_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_eggplant_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cucumber():
    main = s3d.at(body(), x=0, y=25.9, z=0)
    stem = s3d.at(stem_stub(), x=0, y=-94, z=19)
    return s3d.assembly("cucumber", main, stem)


def body(mid=25.9, sections=((-81, 9, 10, 18), (-73, 29, 29, 18), (-52, 33, 33, 18), (-31, 36, 35, 19), (29, 43, 41, 21), (69, 48, 43, 26), (100, 42, 43, 34), (115, 32, 38, 41), (126, 19, 23, 46), (132, 1, 1, 48))):
    stations = [s3d.station(z=y-mid, w=w, d=h, y=-c) for y,w,h,c in sections]
    fruit = s3d.at(s3d.loft("fruit", *stations), rx=-90)
    s3d.material(fruit, "plastic", color="#365b20", roughness=0.65)
    return s3d.group("body", fruit)


def stem_stub(d=7, length=16):
    stem = s3d.cone("stem", d=d, d2=d*0.85, h=length)
    stem = s3d.at(stem, rx=-90)
    s3d.material(stem, "wood" if False else "oak", color="#536332", roughness=0.85)
    return s3d.group("stem_stub", stem)
