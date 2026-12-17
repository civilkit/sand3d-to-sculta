# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_onion_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_onion_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_onion_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def worn_orb():
    body = s3d.at(round_body(), x=0.3, y=7.2)
    patch = s3d.at(raised_patch(), x=-1, y=30.5, z=10.5)
    return s3d.assembly("worn_orb", body, patch)


def round_body(w=75.9, d=73.8, h=75.1):
    body = s3d.loft("body",
        s3d.station(z=0, w=1, d=1, y=-1),
        s3d.station(z=6, w=40, d=37, y=-1),
        s3d.station(z=17, w=63, d=57, y=-0.5),
        s3d.station(z=27, w=72, d=66, y=0),
        s3d.station(z=h/2, w=w, d=71, y=0, n=1.95),
        s3d.station(z=53, w=69, d=65, y=1),
        s3d.station(z=64, w=54, d=50, y=1),
        s3d.station(z=69, w=41, d=38, y=1),
        s3d.station(z=h, w=1, d=1, y=1))
    s3d.material(body, kind="plastic", color="#777973", roughness=0.85)
    return s3d.group("round_body", body)


def raised_patch(w=65, d=35.8, h=36, pitch=8.5, thickness=1.2):
    patch = s3d.loft("raised_band",
        s3d.station(z=14, w=12, d=10, y=4),
        s3d.station(z=22, w=32, d=14, y=7),
        s3d.station(z=28, w=36, d=14, y=10),
        s3d.station(z=34, w=24, d=8, y=9))
    s3d.material(patch, kind="plastic", color="#777973", roughness=0.85)
    flaps = []
    for i in range(-2, 3):
        x = i * pitch
        y = 10 - abs(i)*2
        z = 27 - abs(i)*thickness
        flap = s3d.extrude("flap", s3d.poly([(-pitch*0.65, -pitch), (pitch*0.65, -pitch/2), (pitch/3, pitch)]), h=thickness)
        flap = s3d.at(flap, x=x, y=y, z=z, rx=35, rz=-i*12)
        s3d.material(flap, kind="plastic", color="#777973", roughness=0.85)
        flaps.append(flap)
    return s3d.group("raised_patch", patch, *flaps)
