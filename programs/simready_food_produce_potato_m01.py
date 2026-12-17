# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_m01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_m01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_m01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(oval_body(), x=1.551, y=-1.441, z=0.13)
    return s3d.assembly("pebble", body)


def oval_body(w=109.2, d=67.64, h=57.94, drift_x=9, drift_y=6, fullness=2.2, turn=1, bias=-0.04):
    sections = []
    for z, width, depth in [(0, 1, 1), (2, 55, 22), (6, 80, 41), (14, 98, 58), (19, 105, 64), (28, w, d), (37, 104, 64), (46, 90, 54), (53, 65, 38), (56, 42, 23), (h, 1, 1)]:
        fraction = z / h
        sections.append(s3d.station(z=z, w=width, d=depth, x=drift_x * (0.5 - fraction)-0.5, y=drift_y * (fraction - 0.5)+0.4, n=fullness - max(0, fraction - 0.4) * 0.65 - max(0, 6-z) / 20, taper=bias))
    body = s3d.at(s3d.loft("smooth_stone", *sections), rz=turn)
    s3d.material(body, "concrete", color="#a4987d")
    return s3d.group("oval_body", body)
