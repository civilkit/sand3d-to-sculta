# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_apple_m01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_apple_m01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_apple_m01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def apple():
    body = s3d.at(apple_body(), x=1.925, y=1.868)
    return s3d.assembly("apple", body)


def apple_body(w=68.9, d=66.85, h=69.41, pit_z=55, pit_y=3, n=2.1, taper=0.12):
    body = s3d.loft("fruit", s3d.station(z=2, w=26, d=22, n=n, taper=taper), s3d.station(z=12, w=51, d=47, y=1, n=n, taper=taper), s3d.station(z=29, w=66, d=63, n=n, taper=taper), s3d.station(z=41, w=w, d=d, n=n, taper=taper), s3d.station(z=52, w=66, d=63, y=-1, n=n, taper=taper/2), s3d.station(z=61, w=56, d=49, y=-2, n=n), s3d.station(z=65, w=49, d=40, x=1, y=-4, n=n), s3d.station(z=h, w=1, d=1, x=12, y=-6, n=n))
    hollow = s3d.loft("crown_hollow", s3d.station(z=pit_z, w=1, d=1, x=-2, y=pit_y), s3d.station(z=62, w=24, d=22, x=-8, y=6), s3d.station(z=h+12, w=w, d=d, x=-12, y=22))
    body = s3d.cut(body, hollow)
    s3d.material(body, "glossy_plastic", color="#a72d24", roughness=0.35)
    return s3d.group("apple_body", body)
