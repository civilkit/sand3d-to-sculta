# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lime_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lime_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lime_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    placed = s3d.at(stone(), x=1.073, y=-0.8366)
    return s3d.assembly("pebble", placed)


def stone(w=58.76, d=73.4, h=62.61):
    sections = [(0, 0.5, 0.6, -1), (2, 18, 23, -1), (8, 38, 49, -1), (16, 50, 62, -1), (24, 57, 71, 0.8), (31, w, d, 0), (39, 56, 71, 1.6), (47, 50, 63, 0), (54, 39, 49, 0), (61, 18, 22, 0), (h, 0.5, 0.6, -1)]
    body = s3d.loft("stone", *[s3d.station(z=z, w=sw, d=sd, y=cy, n=1.9) for z, sw, sd, cy in sections])
    s3d.material(body, kind="concrete", color="#b0aaa0")
    return s3d.group("stone", body)
