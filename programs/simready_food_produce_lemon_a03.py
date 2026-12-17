# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def potato():
    placed = s3d.at(body(), x=3.674, y=-0.5711, z=0.265)
    return s3d.assembly("potato", placed)


def body(w=73.39, d=53.0, h=52.0, mid=25.9, cx=3.674):
    sections = [s3d.station(z=-w/2, w=9, d=3),
                s3d.station(z=-25-cx, w=30, d=31),
                s3d.station(z=-18-cx, w=43, d=44),
                s3d.station(z=-11-cx, w=49, d=51),
                s3d.station(z=-4-cx, w=h, d=d),
                s3d.station(z=4-cx, w=h, d=d),
                s3d.station(z=18-cx, w=46, d=47, x=-1, y=0.6),
                s3d.station(z=25-cx, w=38, d=40, x=-1, y=0.6),
                s3d.station(z=32-cx, w=23, d=23, x=-1),
                s3d.station(z=w/2, w=2, d=2, x=-2)]
    solid = s3d.loft("skin", *sections)
    solid = s3d.at(solid, ry=90, z=mid)
    s3d.material(solid, "plastic", color="#947044", roughness=0.85)
    return s3d.group("body", solid)
