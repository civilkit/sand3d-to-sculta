# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_kiwi_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_kiwi_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_kiwi_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(rounded_body(), x=-24.69, y=0, z=24.3, rx=3)
    return s3d.assembly("pebble", body)


def rounded_body(w=50.94, d=39.82, h=47.76):
    # Measured cross-sections along X: distance from the negative pole, vertical span, depth.
    sections = [(0, 0.2, 0.2), (1.69, 15, 11), (3.69, 29, 25), (6.69, 37, 31), (9.69, 42, 36), (14.69, 46, 38), (24.69, h, d), (34.69, 45, 37), (41.69, 39, 29), (44.69, 35, 24), (47.69, 29, 18), (w, 0.2, 0.2)]
    body = s3d.loft("stone", *[s3d.station(z=z, w=sw, d=sd, n=1.9+0.4*(z/w)**2) for z, sw, sd in sections])
    body = s3d.at(body, ry=90)
    s3d.material(body, "concrete", color="#b0aaa0")
    return s3d.group("rounded_body", body)