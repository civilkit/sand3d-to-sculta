# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def pebble():
    body = s3d.at(pebble_body(), x=0, y=0, z=0)
    return s3d.assembly("pebble", body)


def pebble_body(length=109.8, end=7, tilt=-6):
    c = math.cos(math.radians(tilt))
    t = math.sin(math.radians(tilt))
    samples = [(-length/2,end,end,-3,24), (-48,26,29,-3,23.5), (-36,41,49,-1,23), (-18,47,57,1,24), (0,49,60,0,25), (18,47,52,1.5,24), (36,42,41,0,22.5), (48,32,32,-3,21), (length/2,end,end,-4,19)]
    sections = []
    for cx, height, width, cy, cz in samples:
        sections.append(s3d.station(z=cx, w=height, d=width, x=-(cz*c-cy*t), y=cy*c+cz*t, n=2.05 if cx<0 else 1.95))
    body = s3d.loft("stone", *sections)
    body = s3d.at(body, ry=90)
    body = s3d.transform(body, rx=tilt)
    s3d.material(body, "marble", color="#b0afa8", roughness=0.8)
    return s3d.group("pebble_body", body)
