# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_j01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_j01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_j01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(curved_body(), x=0, y=0, z=17)
    return s3d.assembly("banana", body)


def curved_body(h=34, n=2.1, belly_d=40, cap=5, drop=2, shoulder=33):
    body = s3d.loft("peel",
        s3d.station(z=-82, w=cap, d=cap, y=-26, n=n),
        s3d.station(z=-76, w=18, d=31, y=-20, n=n),
        s3d.station(z=-55, w=30, d=belly_d, y=-3, n=n),
        s3d.station(z=-shoulder, w=shoulder, d=belly_d, y=9, n=n),
        s3d.station(z=0, w=h, d=39, y=16, n=n),
        s3d.station(z=48, w=32, d=42, y=8, n=n),
        s3d.station(z=71, w=21, d=38, y=-6, x=drop, n=n),
        s3d.station(z=80, w=9, d=36, y=-23, x=drop, n=n),
        s3d.station(z=86, w=10, d=22, y=-belly_d, x=drop, n=n),
        s3d.station(z=92, w=13, d=22, y=-50, x=cap, n=n),
        s3d.station(z=99, w=cap, d=cap, y=-54, x=cap, n=n))
    body = s3d.at(body, ry=90)
    s3d.material(body, "plastic", color="#e5c52e", roughness=0.48)
    return s3d.group("curved_body", body)
