# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_tangerine_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_tangerine_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_tangerine_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def apple():
    body = s3d.at(fruit_body(), x=0, y=0, z=0.1)
    return s3d.assembly("apple", body)


def fruit_body(w=70, d=69, h=51.5, hollow_d=18, nub_d=2.5):
    body = s3d.loft("skin",
        s3d.station(z=0, w=3, d=4, x=11, y=-5),
        s3d.station(z=5, w=42, d=46, x=3, y=-1),
        s3d.station(z=13, w=63, d=63, y=-1),
        s3d.station(z=26, w=w, d=d, n=2.05),
        s3d.station(z=39, w=64, d=61, x=-1, y=1),
        s3d.station(z=46, w=53, d=44, x=-1, y=3),
        s3d.station(z=h, w=24, d=13, x=-2, y=7))
    bottom = s3d.at(s3d.sphere("bottom_hollow", d=24), x=-14, y=5, z=-16)
    body = s3d.cut(body, bottom)
    bowl = s3d.at(s3d.sphere("crown_hollow", d=hollow_d), x=-5, y=-4, z=48)
    body = s3d.cut(body, bowl)
    nub = s3d.at(s3d.cone("nub", d=nub_d, h=nub_d, d2=nub_d/2), x=-5, y=-4, z=48-nub_d/2)
    body = s3d.join(body, nub)
    s3d.material(body, "plastic", color="#a8ad37", roughness=0.6)
    return s3d.group("fruit_body", body)
