# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def carton():
    body = s3d.at(carton_body(), x=0, y=0, z=0)
    return s3d.assembly("carton", body)


def carton_body(w=71.73, d=71.73, h=248, eave=208, cap_x=17, cap_z=229):
    outline = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, eave), (0, h), (-w/2, eave)])
    body = s3d.at(s3d.extrude("carton", outline, h=d), y=d/2, rx=90)
    s3d.material(body, kind="plastic", color="#f4f1e7")
    seal = s3d.at(sealing_strip(), z=h-2)
    cap = s3d.at(screw_cap(), x=cap_x, y=0, z=cap_z)
    return s3d.group("carton_body", body, seal, cap)


def sealing_strip(w=3, d=71.73, h=19, shoulder=11, tip=1):
    profile = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, shoulder), (tip/2, shoulder+1), (tip/2, h), (-tip/2, h), (-tip/2, shoulder+1), (-w/2, shoulder)])
    seal = s3d.at(s3d.extrude("seal", profile, h=d), y=d/2, rx=90)
    s3d.material(seal, kind="plastic", color="#f4f1e7")
    return s3d.group("sealing_strip", seal)


def screw_cap(d=22, h=9, angle=48):
    cap = s3d.at(s3d.cylinder("cap", d=d, h=h), ry=angle)
    s3d.material(cap, kind="plastic", color="#ffffff")
    return s3d.group("screw_cap", cap)
