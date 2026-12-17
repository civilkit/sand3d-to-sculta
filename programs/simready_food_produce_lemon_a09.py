# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    body = s3d.at(fruit_body(), x=0, y=0, z=0.6)
    return s3d.assembly("lemon", body)


def fruit_body(w=75.9, h=71.72):
    body = s3d.loft("rind",
        s3d.station(z=-50.8, w=1, d=1, x=5, y=5),
        s3d.station(z=-43, w=35, d=32, y=2),
        s3d.station(z=-28, w=62, d=59),
        s3d.station(z=-14, w=73, d=70),
        s3d.station(z=1, w=w, d=h),
        s3d.station(z=22, w=68, d=65, y=1),
        s3d.station(z=37, w=47, d=46, y=1),
        s3d.station(z=44, w=24, d=28, x=2, y=2),
        s3d.station(z=52.4, w=1, d=1, x=3, y=4))
    body = s3d.at(body, rx=-90, z=h/2)
    s3d.material(body, "plastic", color="#dbc43e", roughness=0.65)
    return s3d.group("fruit_body", body)
