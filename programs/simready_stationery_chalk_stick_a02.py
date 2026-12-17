# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_chalk_stick_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_chalk_stick_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_chalk_stick_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    placed = s3d.at(round_rod(), x=-5.653, y=-0.06964, z=0.014)
    return s3d.assembly("rod", placed)


def round_rod(length=86.15, diameter=13.85):
    solid = s3d.cylinder("rod", d=diameter, h=length)
    solid = s3d.at(solid, ry=90, x=-length / 2, z=diameter / 2)
    s3d.material(solid, kind="steel", color="#888888", roughness=0.65)
    return s3d.group("round_rod", solid)
