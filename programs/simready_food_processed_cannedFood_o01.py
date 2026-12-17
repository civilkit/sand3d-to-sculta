# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_o01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_o01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_o01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    placed = s3d.at(body(), z=3.5)
    return s3d.assembly("can", placed)


def body(d=80, h=81.9, top_z=81.5, base_z=-3.5):
    wall = s3d.cylinder("wall", d=d, h=h)
    s3d.material(wall, kind="aluminium", color="#969898")
    top = s3d.at(top_lid(), z=top_z)
    base = s3d.at(base_lid(), z=base_z)
    return s3d.group("body", wall, top, base)


def top_lid(d=81, h=3.9):
    lid = lid_relief(d=d, h=h)
    return s3d.group("top_lid", lid)


def lid_relief(d, h):
    profile = s3d.poly([(0, 0), (d/2, 0), (d/2, h), (39.4, h), (38, h-1), (26, h-2), (24, h-3), (20, h-2), (19, h-3), (14, h-3), (13, h-2.6), (7, h-3.5), (0, h-3.5)])
    lid = s3d.revolve("pressed_lid", profile)
    s3d.material(lid, kind="aluminium", color="#969898")
    return lid


def base_lid(d=81, h=3.9):
    lid = s3d.at(lid_relief(d=d, h=h), rx=180, z=h)
    return s3d.group("base_lid", lid)
