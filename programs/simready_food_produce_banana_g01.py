# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def banana():
    body = s3d.at(banana_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def banana_body(mid=19.3, tilt=15, drop=20):
    sections = [(-83.23,36,5,8), (-75,36,12,12), (-71,32,14,11), (-65,21,27,17), (-54,10,33,28), (-30,-3,34,36), (5,-8,35,38.6), (45,3,35,34), (70,19,27,23), (81.27,28,1,1)]
    a = math.radians(tilt)
    skin = s3d.loft("peel", *[s3d.station(z=x, w=h, d=d, x=y*math.sin(a)+max(y,0)/drop, y=y*math.cos(a)) for x,y,d,h in sections])
    skin = s3d.at(skin, ry=90)
    skin = s3d.transform(skin, rx=tilt)
    skin = s3d.at(skin, y=mid*math.sin(a), z=mid)
    s3d.material(skin, "plastic", color="#edce36")
    return s3d.group("banana_body", skin)
