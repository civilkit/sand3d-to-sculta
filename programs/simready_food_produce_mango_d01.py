# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def teardrop():
    placed = s3d.at(body(), y=-6)
    return s3d.assembly("teardrop", placed)


def body(d=149, broad=74.5, level=44):
    shape = s3d.loft("skin",
        s3d.station(z=0, w=0.3, d=0.3, y=2, x=2),
        s3d.station(z=3.5, w=38, d=43, y=2, x=2),
        s3d.station(z=9.5, w=61, d=60, y=2, x=3),
        s3d.station(z=17.5, w=78, d=71, y=2, x=2),
        s3d.station(z=36.5, w=100, d=85, y=1, x=1),
        s3d.station(z=58.5, w=108, d=86, y=-1),
        s3d.station(z=98.5, w=94, d=74, y=-5, x=-2),
        s3d.station(z=124.5, w=74, d=57, y=-9, x=3),
        s3d.station(z=140, w=48, d=37, y=-11, x=8),
        s3d.station(z=d, w=0.3, d=0.3, y=-11, x=9))
    shape = s3d.at(shape, rx=90, y=broad, z=level)
    s3d.material(shape, kind="plastic", color="#e6e6e6")
    return s3d.group("body_group", shape)
