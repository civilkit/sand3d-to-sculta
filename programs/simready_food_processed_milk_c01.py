# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def carton():
    body = s3d.at(carton_body(), x=0.24, y=-0.88, z=0.13)
    return s3d.assembly("carton", body)


def carton_body(w=60.48, d=60.5, wall_h=82, roof_h=18):
    profile = s3d.poly([(-d/2, 0), (d/2, 0), (d/2, wall_h), (0, wall_h+roof_h), (-d/2, wall_h)])
    body = s3d.at(s3d.extrude("carton", profile, h=w), x=-w/2, rx=90, rz=90)
    s3d.material(body, "plastic", color="#f4f1e6")
    seal = s3d.at(ridge_strip(), x=0, y=0, z=wall_h+roof_h-2)
    cap = s3d.at(screw_cap(), x=0, y=12, z=wall_h+roof_h-12*roof_h/(d/2)-0.5, rx=-math.degrees(math.atan(roof_h/(d/2))))
    return s3d.group("carton_body", body, seal, cap)


def ridge_strip(w=60.48, d=1.5, h=17, r=2):
    profile = s3d.rect(w=w, d=h, r=r)
    seal = s3d.at(s3d.extrude("ridge_seal", profile, h=d), y=d/2, z=h/2, rx=90)
    s3d.material(seal, "plastic", color="#f4f1e6")
    return s3d.group("ridge_strip", seal)


def screw_cap(d=20, h=9, edge=0.5):
    cap = s3d.cylinder("cap", d=d, h=h)
    s3d.fillet(cap, r=edge, edges="top")
    s3d.material(cap, "plastic", color="#ecebe5")
    return s3d.group("screw_cap", cap)
