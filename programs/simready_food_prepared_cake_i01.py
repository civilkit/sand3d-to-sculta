# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_cake_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_cake_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_cake_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def spiral_slice():
    slab = s3d.at(layered_slab(), x=0, y=-3.9, z=0.8)
    return s3d.assembly("spiral_slice", slab)


def layered_slab(w=52.3, d=119.7, h=40.8):
    body = s3d.box("cake", w=w, d=d, h=h)
    s3d.material(body, "plastic", color="#704326")
    mound = s3d.at(spiral_mound(), x=0, y=32.4, z=h-1.6)
    return s3d.group("layered_slab", body, mound)


def spiral_mound(w=36, h=31.4, flutes=16, twist=100):
    levels = [(0,24),(3,30),(9,w),(16,32),(22,20),(28,6),(h,0.3)]
    core = s3d.loft("cream_core", *[s3d.station(z=z,w=diam*0.84,d=diam*0.84) for z,diam in levels])
    ridge = s3d.loft("flute", *[s3d.station(z=z,w=diam*0.14,d=diam*0.14,x=diam*0.43*math.cos(math.radians(twist*z/h)),y=diam*0.43*math.sin(math.radians(twist*z/h))) for z,diam in levels])
    ridges = s3d.at(ridge,on=s3d.ring(n=flutes,r=0))
    s3d.material(core,"plastic",color="#f1dfbe")
    for rib in ridges:
        s3d.material(rib,"plastic",color="#f1dfbe")
    return s3d.group("spiral_mound",core,ridges)