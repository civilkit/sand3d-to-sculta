# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(curved_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def curved_body(h=31.56, mid=16, tip=77):
    sections = [(-84.8,30,2,3),(-81,27,19,11),(-70,15,38,24),(-56,6,43,28),(-33,-8,38,30),(2,-16,36,h),(34,-9,39,30),(54,3,44,28),(63,9,43,25),(72,12,29,17),(tip,11,2,3)]
    solid = s3d.loft("fruit", *[s3d.station(z=x, w=t, d=d, y=y, x=-x/70) for x,y,d,t in sections])
    solid = s3d.at(solid, ry=90, z=mid)
    s3d.material(solid, "plastic", color="#e3bd38")
    stem = s3d.at(stalk(), x=70, y=28, z=10)
    return s3d.group("curved_body", solid, stem)


def stalk(length=32, width=10, thick=7):
    solid = s3d.loft("stem", s3d.station(z=0,w=width,d=thick), s3d.station(z=length/3,w=width/2,d=thick/2,x=1), s3d.station(z=length*0.8,w=3,d=3,x=6), s3d.station(z=length,w=4,d=4,x=11), s3d.station(z=length+1,w=1,d=1,x=11))
    solid = s3d.at(solid, rx=-90, z=thick/2)
    s3d.material(solid, "plastic", color="#88723b")
    return s3d.group("stalk", solid)
