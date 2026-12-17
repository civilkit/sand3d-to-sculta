# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bean():
    body = s3d.at(bean_body(), x=0, y=0, z=0)
    return s3d.assembly("bean", body)


def bean_body(h=62.63, tip=0.3, n=2.1):
    skin = s3d.loft("bean_skin",
        s3d.station(z=-58.48, w=tip, d=tip, x=8, y=-4),
        s3d.station(z=-55, w=27, d=21, x=8, y=-4),
        s3d.station(z=-48, w=44, d=37, x=5, y=-2),
        s3d.station(z=-39, w=53, d=44, x=2, y=-1),
        s3d.station(z=-17, w=64, d=55, x=-3, n=n),
        s3d.station(z=12, w=72, d=62, x=-1, n=n),
        s3d.station(z=34, w=62, d=54, x=1, n=n),
        s3d.station(z=46, w=43, d=39, x=2),
        s3d.station(z=49, w=31, d=32, x=4, y=1),
        s3d.station(z=53.32, w=tip, d=tip, x=7, y=2))
    skin = s3d.at(skin, rx=-90, ry=-5, x=0, z=h/2)
    s3d.material(skin, "plastic", color="#e6e6e6")
    return s3d.group("bean_body", skin)
