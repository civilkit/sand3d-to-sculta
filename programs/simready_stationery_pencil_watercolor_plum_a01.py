# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_pencil_watercolor_plum_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_pencil_watercolor_plum_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_pencil_watercolor_plum_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pointed_rod():
    shaft_placed = s3d.at(shaft(), x=2.748, y=-4.213, z=0.014)
    return s3d.assembly("pointed_rod", shaft_placed)


def shaft(diameter=8.334, length=203.3, taper_length=18.5):
    radius = diameter / 2
    rod = s3d.revolve("rod", s3d.poly(pts=[(0, 0), (radius, taper_length), (radius, length), (0, length)]))
    rod = s3d.at(rod, rx=-90, y=-length / 2, z=radius)
    s3d.material(rod, kind="steel", color="#888888")
    return s3d.group("shaft_group", rod)
