# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_chalk_stick_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_chalk_stick_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_chalk_stick_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    part = s3d.at(cylindrical_rod(), x=3.146, y=0.1435, z=0.029)
    return s3d.assembly("rod", part)


def cylindrical_rod(length=85.45, diameter=13.74, edge_r=0.6):
    solid = s3d.cylinder("rod", d=diameter, h=length)
    solid = s3d.fillet(solid, r=edge_r, edges="top bottom")
    solid = s3d.at(solid, ry=90, x=-length / 2, z=diameter / 2)
    s3d.material(solid, kind="steel", color="#888888", roughness=0.45)
    return s3d.group("cylindrical_rod", solid)
