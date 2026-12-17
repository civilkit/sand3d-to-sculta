# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_pencil_watercolor_orange_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_pencil_watercolor_orange_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_pencil_watercolor_orange_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pointed_rod():
    placed = s3d.at(shaft(), x=2.874, y=-5.054, z=0.012)
    return s3d.assembly("pointed_rod", placed)


def shaft(diameter=8.334, length=205.7, point_length=19.4, rim_radius=1.2):
    body = s3d.cylinder("body", d=diameter, h=length-point_length)
    body = s3d.fillet(body, r=rim_radius, edges="bottom")
    tip = s3d.at(s3d.cone("point", d=diameter, h=point_length), z=length-point_length)
    body = s3d.join(body, tip)
    body = s3d.at(body, y=length/2, z=diameter/2, rx=90)
    s3d.material(body, kind="steel", color="#888888", roughness=0.45)
    return s3d.group("shaft_group", body)
