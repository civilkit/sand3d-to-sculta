# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    lump = s3d.at(rounded_lump(), x=0.07259, y=1.122, z=0.035)
    return s3d.assembly("pebble", lump)


def rounded_lump(w=71.88, d=98.99, h=71.57, n=1.9):
    levels = [(0, 0.5, 0.5), (2, 27, 32), (5, 43, 53), (10, 54, 69), (21, 69, 91), (34, w, d), (46, 67, 94), (56, 56, 76), (65, 40, 50), (69, 22, 26), (h, 0.5, 0.5)]
    stone = s3d.loft("stone", *[s3d.station(z=z, w=a, d=b, n=n) for z, a, b in levels])
    s3d.material(stone, "concrete", color="#aaa69b")
    return s3d.group("rounded_lump", stone)
