# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_orange_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_orange_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_orange_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def citrus():
    body = s3d.at(fruit_body(), x=1.1, y=-0.2, z=0.1)
    return s3d.assembly("citrus", body)


def fruit_body(w=80.4, d=81.3, h=66):
    body = s3d.loft("skin",
        s3d.station(z=0, w=26, d=29),
        s3d.station(z=4, w=51, d=53),
        s3d.station(z=12, w=68, d=70),
        s3d.station(z=21, w=78, d=79),
        s3d.station(z=30, w=w, d=d),
        s3d.station(z=41, w=77, d=77),
        s3d.station(z=51, w=66, d=66),
        s3d.station(z=56, w=56, d=57),
        s3d.station(z=60, w=44, d=47, y=1),
        s3d.station(z=64, w=22, d=23, x=2, y=6),
        s3d.station(z=h, w=2, d=2, x=2, y=6))
    s3d.material(body, "plastic", color="#e88b16", roughness=0.65)
    return s3d.group("fruit_body", body)
