# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_chalk_stick_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_chalk_stick_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_chalk_stick_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    part = s3d.at(cylindrical_rod(), x=0.2313, y=-0.7325, z=0.018)
    return s3d.assembly("rod", part)


def cylindrical_rod(diameter=13.86, length=84.5):
    solid = s3d.at(s3d.cylinder("rod_stock", d=diameter, h=length), ry=0, rx=90, y=length / 2, z=diameter / 2)
    s3d.material(solid, kind="steel", color="#858787")
    return s3d.group("cylindrical_rod", solid)
