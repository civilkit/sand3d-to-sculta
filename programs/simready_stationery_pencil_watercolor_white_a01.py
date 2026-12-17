# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_pencil_watercolor_white_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_pencil_watercolor_white_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_pencil_watercolor_white_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def stylus():
    shaft = s3d.at(pointed_shaft(), x=2.748, y=-4.213, z=0.027)
    return s3d.assembly("stylus", shaft)


def pointed_shaft(diameter=8.334, length=203.3, taper_length=16, tip_diameter=1.4, end_bevel=1.2):
    r = diameter / 2
    profile = s3d.poly([(0, 0), (tip_diameter / 2, 0), (r, taper_length), (r, length - end_bevel), (r - end_bevel, length), (0, length)])
    shaft = s3d.revolve("shaft", profile)
    shaft = s3d.at(shaft, y=-length / 2, z=r, rx=-90)
    s3d.material(shaft, "steel", color="#8b8c8e", roughness=0.45)
    return s3d.group("pointed_shaft", shaft)
