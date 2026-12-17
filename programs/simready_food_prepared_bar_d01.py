# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def stone_slab():
    placed = s3d.at(slab(), x=0.1339, y=-1.083, z=0.95)
    return s3d.assembly("stone_slab", placed)


def slab(w=44, d=119, h=13.7, edge_r=2):
    stone = s3d.box("stone", w=w, d=d, h=h)
    stone = s3d.fillet(stone, r=edge_r)
    s3d.material(stone, kind="concrete", color="#858580")
    return s3d.group("slab", stone)
