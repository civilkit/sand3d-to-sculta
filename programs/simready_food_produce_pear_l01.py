# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_pear_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_pear_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_pear_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pear():
    fruit = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("pear", fruit)


def fruit_body(n=2.05, tilt=-4, stem_x=-5, stem_y=-40, stem_z=14):
    sections = [(-47, 3, 8, 14), (-43, 22, 25, 15), (-37, 32, 41, 21), (-31, 36, 52, 26), (-19, 49, 66, 34), (2, 61, 73, 37), (15, 56, 68, 39), (22, 49, 61, 41), (29, 38, 46, 40), (35, 23, 31, 42), (38, 1, 2, 46)]
    body = s3d.loft("fruit", *[s3d.station(z=-y, w=w, d=d, y=z, n=n) for y,w,d,z in reversed(sections)])
    body = s3d.at(body, rx=90)
    body = s3d.transform(body, ry=tilt, x=2)
    s3d.material(body, "plastic", color="#b8ad48", roughness=0.65)
    stalk = s3d.at(stem(), x=stem_x, y=stem_y, z=stem_z)
    return s3d.group("fruit_body", body, stalk)


def stem(d=1.7, length=14, bend=2):
    stalk = s3d.wire("stalk", s3d.spline([(0,0,0), (0,-length/2,-bend/2), (-bend,-length,-bend)]), d=d)
    s3d.material(stalk, "wood" if False else "walnut", color="#665035")
    return s3d.group("stem", stalk)
