# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(carton_body(), x=0, y=0, z=0)
    strip = s3d.at(sealing_strip(), z=250.5)
    cap = s3d.at(screw_cap(), x=22, y=0, z=235.5)
    return s3d.assembly("carton", body, strip, cap)


def carton_body(w=88.4, d=88.8, eave=220, ridge=251):
    profile = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, eave), (0, ridge), (-w/2, eave)])
    body = s3d.at(s3d.extrude("carton", profile, h=d), y=d/2, rx=90)
    s3d.material(body, kind="plastic", color="#f4f0df", roughness=0.7)
    return s3d.group("carton_body", body)


def sealing_strip(w=2, d=88.8, h=14):
    strip = s3d.box("seal", w=w, d=d, h=h)
    s3d.material(strip, kind="plastic", color="#f4f0df", roughness=0.7)
    return s3d.group("sealing_strip", strip)


def screw_cap(d=28, h=12, collar_d=30, collar_h=2, tilt=35):
    collar = s3d.cylinder("collar", d=collar_d, h=collar_h)
    lid = s3d.at(s3d.cylinder("cap", d=d, h=h), z=collar_h/2)
    cap = s3d.join(collar, lid)
    cap = s3d.at(cap, ry=tilt)
    s3d.material(cap, kind="plastic", color="#f7f7f0", roughness=0.35)
    return s3d.group("screw_cap", cap)
