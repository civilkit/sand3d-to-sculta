# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    fruit = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", fruit)


def fruit_body(sections=((-70,-32,15,12),(-60,-17,40,21),(-40,0,42,30),(-10,13,35,33),(20,11,35,33),(50,-3,39,31),(75,-19,32,26),(88,-34,3,5)), crown=17, drop=0.17, squareness=2.2):
    rings = [s3d.station(z=x, w=h, d=d, x=-crown+max(0,x-50)*drop, y=y, n=squareness) for x,y,d,h in sections]
    body = s3d.at(s3d.loft("peel", *rings), ry=90)
    s3d.material(body, "plastic", color="#e7c644", roughness=0.6)
    stem = s3d.at(stalk(), x=-71.3, y=-44.8, z=11)
    return s3d.group("fruit_body", body, stem)


def stalk(sections=((-60,-76,5,6),(-56,-77,13,10),(-50,-74,12,10),(-42,-70,12,9),(-34,-65,11,10),(-29,-63,14,13)), base_x=-71.3, base_y=-44.8, center_h=6):
    rings = [s3d.station(z=y-base_y, w=w, d=h, x=x-base_x, y=-center_h, n=2) for y,x,w,h in sections]
    stem = s3d.at(s3d.loft("stem", *rings), rx=-90)
    s3d.material(stem, "plastic", color="#8d7838", roughness=0.8)
    return s3d.group("stalk", stem)
