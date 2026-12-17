# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def pepper():
    fruit = s3d.at(body(), x=7.2, y=-0.8, z=0)
    stem = s3d.at(stalk(), x=29, y=86.1, z=5)
    return s3d.assembly("pepper", fruit, stem)

def body(h=31.6, n=2.1):
    sections = [(-81.4, 32.8, 1, 1), (-68.2, 20.8, 28, 23), (-44.2, 5.8, 37, 29), (-9.2, -12.2, 36, 30), (25.8, -20.2, 33, 30), (50.8, -18.2, 33, 27), (69.8, -9.2, 28, 17), (80.8, 7.8, 10, 7)]
    ob = s3d.loft("fruit", *[s3d.station(z=-y, x=x, y=h/2-max(x,0)*0.1, w=w, d=d, n=n) for y,x,w,d in sections])
    ob = s3d.at(ob, rx=90)
    s3d.material(ob, "glossy_plastic", color="#c7b52d", roughness=0.38)
    return s3d.group("body", ob)

def stalk(w=36, d=22.7, h=22):
    sections = [(-7, -17, 13, 10, 7), (-2, -8, 13, 9, 7), (3, 2, 12, 13, 12), (7, 10, 11, 18, 19), (11, 17, 9, 1, 2)]
    ob = s3d.loft("stem", *[s3d.station(z=-y, x=x, y=z, w=a, d=b) for y,x,z,a,b in sections])
    ob = s3d.at(ob, rx=90)
    s3d.material(ob, "plastic", color="#647237", roughness=0.7)
    return s3d.group("stalk", ob)