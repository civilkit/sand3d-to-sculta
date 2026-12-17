# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    stem = s3d.at(stalk(), x=0, y=0, z=0)
    return s3d.assembly("banana", body, stem)


def fruit_body(h=32, sections=((-64,26,27,12),(-56,12,39,23),(-32,-2,41,31),(3,-12,37,32),(27,-9,38,32),(50,3,42,31),(70,18,43,28),(82,30,33,18),(87,36,3,3))):
    profiles = [s3d.station(z=x, w=t, d=d, x=-h/2 + max(0,x-50)/12, y=y, n=2) for x,y,d,t in sections]
    body = s3d.at(s3d.loft("peel", *profiles), ry=90)
    s3d.material(body, "plastic", color="#e6c434", roughness=0.65)
    return s3d.group("fruit_body", body)


def stalk(h=16, sections=((-81,67,3,5),(-78,65,10,11),(-74,58,9,9),(-69,45,8,7),(-64,32,10,8),(-60,23,15,13))):
    profiles = [s3d.station(z=x, w=t, d=d, x=-h, y=y, n=2) for x,y,d,t in sections]
    stem = s3d.at(s3d.loft("stalk_skin", *profiles), ry=90)
    s3d.material(stem, "plastic", color="#a6a039", roughness=0.8)
    return s3d.group("stalk", stem)
