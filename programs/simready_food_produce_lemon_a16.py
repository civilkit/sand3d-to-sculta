# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a16).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a16" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a16, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def skull():
    mass = s3d.at(skull_mass(), x=0, y=0, z=0)
    return s3d.assembly("skull", mass)


def skull_mass(front=56, back=-52, mid=36):
    sections = [(back, 1, 1, 0), (-43, 36, 33, 2), (-32, 57, 54, 0), (-18, 70, 67, 0), (1, 76, 72, 0), (21, 69, 66, 1), (36, 48, 47, 1), (43, 32, 31, 1), (51, 16, 17, 5), (front, 1, 1, 8)]
    dome = s3d.loft("dome", *[s3d.station(z=y, w=w, d=h, y=drop, x=drop/2) for y, w, h, drop in sections])
    dome = s3d.at(dome, rx=-90, z=mid)
    s3d.material(dome, "ceramic", color="#e6e2d9")
    return s3d.group("skull_mass", dome)
