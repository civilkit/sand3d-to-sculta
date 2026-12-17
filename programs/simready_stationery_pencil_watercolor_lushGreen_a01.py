# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_pencil_watercolor_lushGreen_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_pencil_watercolor_lushGreen_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_pencil_watercolor_lushGreen_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pin():
    shaft = s3d.at(pointed_shaft(), x=2.874, y=-5.054, z=0.014)
    return s3d.assembly("pin", shaft)


def pointed_shaft(diameter=8.334, length=205.7, point_length=19.2, rim_radius=1.5):
    radius = diameter / 2
    solid = s3d.revolve("shaft", s3d.poly([(0, 0), (radius, point_length), (radius, length), (0, length)]))
    s3d.fillet(solid, r=rim_radius, edges="top")
    solid = s3d.at(solid, y=-length / 2, z=radius, rx=-90)
    s3d.material(solid, kind="steel", color="#888a8c", roughness=0.38)
    return s3d.group("pointed_shaft", solid)
