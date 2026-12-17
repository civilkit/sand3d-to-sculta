# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    stem = s3d.at(stalk(), x=0, y=0, z=0)
    return s3d.assembly("banana", body, stem)


def fruit_body(profiles=((-83,38,9,14),(-77,33,26,17),(-65,22,40,27,15),(-25,-6,42,34,18),(15,-20,38,35,18),(43,-17,37,31,16),(60,-6,41,24,13),(71,15,14,10)), squareness=2.1, tip_z=14):
    sections = []
    for y,x,w,h,*center in profiles:
        zc = next(iter(center), min(h, tip_z))
        sections.append(s3d.station(z=y, x=x, y=-zc, w=w, d=h, n=squareness))
    fruit = s3d.at(s3d.loft("fruit", *sections), rx=-90)
    s3d.material(fruit, "plastic", color="#edc637", roughness=0.6)
    return s3d.group("fruit_body", fruit)


def stalk(profiles=((67,10,23,11,10),(74,26,20,10,9),(81,38,12,10,9),(84,43,16,15,11),(87,43,15,19,10),(89,45,6,10,11)), squareness=1.4, shaft_n=2):
    sections = [s3d.station(z=y, x=x, y=-zc, w=w, d=h, n=shaft_n if y < 84 else squareness) for y,x,w,h,zc in profiles]
    stem = s3d.at(s3d.loft("stem", *sections), rx=-90)
    s3d.material(stem, "plastic", color="#80713c", roughness=0.8)
    return s3d.group("stalk", stem)
