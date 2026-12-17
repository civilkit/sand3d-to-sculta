# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_chalk_stick_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_chalk_stick_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_chalk_stick_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    part = s3d.at(cylindrical_rod(), x=0.04527, y=0.1224, z=0.022)
    return s3d.assembly("rod", part)


def cylindrical_rod(length=86.3, diameter=13.82):
    body = s3d.cylinder("rod", d=diameter, h=length)
    body = s3d.at(body, x=-length / 2, z=diameter / 2, ry=90)
    s3d.material(body, kind="steel", color="#888888")
    return s3d.group("cylindrical_rod", body)
