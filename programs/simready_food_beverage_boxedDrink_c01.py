# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_boxedDrink_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_boxedDrink_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_boxedDrink_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def casing():
    placed = s3d.at(body(), y=0.05224, z=0.75)
    return s3d.assembly("casing", placed)


def body(w=41.89, d=47.17, h=101.1, base_w=30, base_d=35):
    skin = s3d.loft("skin",
        s3d.station(z=0, w=base_w, d=base_d, n=8),
        s3d.station(z=5.25, w=36, d=41, n=7.8),
        s3d.station(z=13.25, w=41, d=46, n=4),
        s3d.station(z=50.25, w=w, d=d, n=3.5),
        s3d.station(z=87.25, w=41, d=47, n=3.5),
        s3d.station(z=96.25, w=36, d=42, n=4.9),
        s3d.station(z=h, w=33, d=39, n=4.7))
    s3d.material(skin, "plastic", color="#777777")
    return s3d.group("body", skin)
