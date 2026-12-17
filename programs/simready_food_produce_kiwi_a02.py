# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_kiwi_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_kiwi_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_kiwi_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    placed = s3d.at(stone(), x=0, y=-12, z=0.15)
    return s3d.assembly("rounded_stone", placed)


def stone(w=53.3, d=36.3, h=59.38, cx=0.8, n=1.9):
    sections = [(0, 52, 59), (4, w, h), (10, 51.3, 57.2), (17, 47.3, 53.2), (24, 41, 46), (28, 33, 37), (32, 18, 26), (35, 8, 20), (d, 1, 10)]
    body = s3d.loft("stone", *[s3d.station(z=y, w=a, d=b, n=n) for y, a, b in sections])
    body = s3d.at(body, rx=-90, x=cx, z=h/2)
    s3d.material(body, "concrete", color="#b6b3aa")
    return s3d.group("stone", body)
