# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_tangerine_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_tangerine_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_tangerine_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def stone():
    lump = s3d.at(rounded_lump(), x=-0.1758, y=0.1122)
    return s3d.assembly("stone", lump)


def rounded_lump(w=59.99, d=59.85, h=51.78, n=2):
    body = s3d.loft("stone_body",
        s3d.station(z=0, w=24, d=24, y=1, n=n),
        s3d.station(z=1, w=30, d=30, y=1, n=n),
        s3d.station(z=4, w=39, d=40, y=1, n=n),
        s3d.station(z=7, w=47, d=47, y=1, n=n),
        s3d.station(z=11, w=53, d=53, y=1, n=n),
        s3d.station(z=20, w=59, d=59, n=n),
        s3d.station(z=24, w=w, d=d, n=n),
        s3d.station(z=32, w=58, d=57, n=n),
        s3d.station(z=41, w=50, d=49, y=-1, n=n),
        s3d.station(z=48, w=37, d=35, y=-1, n=n),
        s3d.station(z=50, w=24, d=17, y=2, n=n),
        s3d.station(z=h, w=2, d=2, y=2, n=n))
    s3d.material(body, "concrete", color="#e6e6e6")
    return s3d.group("rounded_lump", body)
