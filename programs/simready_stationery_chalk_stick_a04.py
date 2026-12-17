# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_chalk_stick_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_chalk_stick_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_chalk_stick_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    placed = s3d.at(round_rod(), x=-2.982, y=0.3645, z=0.013)
    return s3d.assembly("rod", placed)


def round_rod(diameter=13.78, length=86.1, bevel=1.1):
    solid = s3d.cylinder("rod", d=diameter, h=length)
    solid = s3d.chamfer(solid, d=bevel, edges="top bottom")
    solid = s3d.at(solid, y=length / 2, z=diameter / 2, rx=90)
    s3d.material(solid, kind="steel", color="#888888", roughness=0.65)
    return s3d.group("round_rod", solid)
