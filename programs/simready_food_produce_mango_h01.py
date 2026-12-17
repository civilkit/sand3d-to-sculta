# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def mango():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("mango", body)


def fruit_body(sections=((-78, 1, 4), (-73, 38, 4), (-64, 62, 2), (-54, 77, 0), (-20, 105, -3), (3, 115, -1), (25, 111, 1), (48, 89, 5), (56, 71, 7), (65, 33, 10), (68, 1, 10)), depth_ratio=0.92, depth_gradient=4000, center_h=52, rise=20, plateau=30, squareness=2.08, tilt=-10):
    c = math.cos(math.radians(tilt))
    sn = math.sin(math.radians(tilt))
    stations = []
    for y, w, x in sections:
        height = center_h + min(y, plateau)/rise
        d = w*(depth_ratio-y/depth_gradient)
        major = math.sqrt((w*w*c*c-d*d*sn*sn)/(c*c-sn*sn))
        minor = math.sqrt((d*d*c*c-w*w*sn*sn)/(c*c-sn*sn))
        stations.append(s3d.station(z=y, w=major, d=minor, x=x*c-height*sn, y=-x*sn-height*c, n=squareness))
    skin = s3d.loft("skin", *stations)
    skin = s3d.transform(skin, rz=tilt)
    skin = s3d.transform(skin, rx=-90)
    s3d.material(skin, "plastic", color="#d1ad36", roughness=0.5)
    nub = s3d.at(stem_nub(), x=-16, y=59, z=53)
    return s3d.group("fruit_body", skin, nub)


def stem_nub(root_d=10, tip_d=3, length=11):
    nub = s3d.cone("nub", d=root_d, d2=tip_d, h=length)
    nub = s3d.at(nub, rx=-90)
    s3d.material(nub, "oak", color="#786044")
    return s3d.group("stem_nub", nub)
