# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_chalk_stick_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_chalk_stick_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_chalk_stick_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    part = s3d.at(cylindrical_rod(), x=-0.7012, y=0.006075, z=0.011)
    return s3d.assembly("rod", part)


def cylindrical_rod(length=86.34, diameter=13.8):
    solid = s3d.cylinder("rod", d=diameter, h=length)
    solid = s3d.at(solid, x=-length / 2, z=diameter / 2, ry=90)
    s3d.material(solid, kind="steel", color="#888888", roughness=0.55)
    return s3d.group("cylindrical_rod", solid)
