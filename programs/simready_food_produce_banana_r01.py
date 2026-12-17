# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_r01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_r01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_r01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    fruit = s3d.at(body(), x=0, y=0, z=0)
    return s3d.assembly("banana", fruit)


def body(sections=((-80,23,10,16,17),(-70,12,13,37,26),(-62,9,15,45,30),(-50,0,17,41,33),(-5,-9,20.5,40,36),(32,-5,20,39,35),(66,5,17,36,33),(95,18,13,19,17)), tip=(102.4,23,11), tip_d=1):
    profiles = [s3d.station(z=x, x=-z, y=y, w=h, d=w) for x,y,z,w,h in sections]
    tx, ty, tz = tip
    profiles.append(s3d.station(z=tx, x=-tz, y=ty, w=tip_d, d=tip_d))
    fruit = s3d.loft("skin", *profiles)
    fruit = s3d.at(fruit, ry=90)
    s3d.material(fruit, "plastic", color="#f1ca35")
    stalk = s3d.at(stem(), x=0, y=0, z=0)
    return s3d.group("body", fruit, stalk)


def stem(sections=((28,-71,10,16,16),(38,-73,7,11,10),(54,-77,5,10,9),(70,-79,5,8,8),(75,-79,5,8,10),(78,-76,5,2,3))):
    stalk = s3d.loft("stalk", *[s3d.station(z=y, x=x, y=-z, w=w, d=h) for y,x,z,w,h in sections])
    stalk = s3d.at(stalk, rx=-90)
    s3d.material(stalk, "plastic", color="#8b8134", roughness=0.65)
    return s3d.group("stem", stalk)
