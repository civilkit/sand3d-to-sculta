# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mushroom_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mushroom_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mushroom_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mushroom():
    root = s3d.at(cap(), x=0, y=-15, z=0)
    return s3d.assembly("mushroom", root)


def cap(w=37.7, h=33.5, d=23.9):
    sections = []
    for y, width, height, cx, cz in [(-27,1,1,-4,10),(-24,24,22,-1,13),(-19,35,29,-1,15),(-16,37,30,0,17),(-13,37,27,1,20),(-10,33,20,2,23),(-7,20,11,7,26),(-4,1,1,9,23)]:
        sections.append(s3d.station(z=y, w=width, d=height, x=cx, y=-cz, n=2))
    solid = s3d.at(s3d.loft("rounded_cap", *sections), rx=-90, y=15)
    s3d.material(solid, "plastic", color="#a18d72", roughness=0.85)
    stem = s3d.at(stalk(), x=0, y=15, z=0)
    return s3d.group("cap", solid, stem)


def stalk(w=16, d=43, h=17, squareness=1.8):
    sections = []
    for y, width, height, cx, cz in [(-9,15,14,0,15),(-2,14,13,0,13),(8,14,13,0,10),(13,14,14,0,9),(18,15,16,1,9),(23,16,16,1,9),(28,14,14,0,10),(32,11,10,-1,11),(34,1,1,0,11)]:
        sections.append(s3d.station(z=y, w=width, d=height, x=cx, y=-cz, n=squareness))
    solid = s3d.at(s3d.loft("bent_stalk", *sections), rx=-90)
    s3d.material(solid, "plastic", color="#c1af91", roughness=0.9)
    return s3d.group("stalk", solid)
