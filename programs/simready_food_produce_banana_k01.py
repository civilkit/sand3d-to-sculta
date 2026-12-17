# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_k01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_k01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_k01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(banana_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def banana_body(sections=((-70,12,22,31),(-58,26,39,10),(-40,33,41,-3),(-10,36,37,-13),(20,36,38,-8),(50,34,39,5),(73,26,29,15),(84,13,15,22),(89,1,1,28)), center_h=18, roundness=2.05):
    skin = s3d.loft("fruit", *[s3d.station(z=x, w=h, d=d, x=-center_h, y=y, n=roundness) for x,h,d,y in sections])
    skin = s3d.at(skin, ry=90)
    s3d.material(skin, "plastic", color="#edce36", roughness=0.65)
    stalk = s3d.at(stem(), x=0, y=0, z=0)
    return s3d.group("banana_body", skin, stalk)


def stem(sections=((-89,3,4,59),(-87,10,8,59),(-84,13,11,56),(-80,12,13,51),(-73,10,17,40),(-68,15,26,27)), center_h=17, roundness=1.9):
    stalk = s3d.loft("stalk", *[s3d.station(z=x, w=h, d=d, x=-center_h, y=y, n=roundness) for x,h,d,y in sections])
    stalk = s3d.at(stalk, ry=90)
    s3d.material(stalk, "plastic", color="#aaa043", roughness=0.8)
    return s3d.group("stem", stalk)
