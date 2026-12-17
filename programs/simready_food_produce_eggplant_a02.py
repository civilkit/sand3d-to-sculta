# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_eggplant_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_eggplant_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_eggplant_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cucumber():
    placed = s3d.at(body(), x=0, z=0)
    return s3d.assembly("cucumber", placed)


def body(sections=((-110, 12, 19, 1), (-106, 11, 19, 25), (-97, 8, 20, 35, 40), (-73, -1, 21, 42, 45), (-36, -8, 23, 42, 41), (0, -6, 21, 41), (40, -4, 20, 36, 32), (65, -1, 20, 33, 32), (90, 1, 20, 28, 30), (110, 3, 19, 1))):
    stations = []
    for along, center_y, center_z, height, *width in sections:
        stations.append(s3d.station(z=along, w=height, d=next(iter(width), height), x=-center_z, y=center_y))
    solid = s3d.loft("smooth_body", *stations)
    solid = s3d.at(solid, ry=90)
    s3d.material(solid, "plastic", color="#48612d", roughness=0.65)
    return s3d.group("body", solid)
