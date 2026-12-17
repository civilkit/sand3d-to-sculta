# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_boxedDrink_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_boxedDrink_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_boxedDrink_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(carton_body(), z=0)
    return s3d.assembly("carton", body)


def carton_body(w=90, d=90, eave=198, ridge=217, ridge_w=3, ridge_d=78):
    walls = s3d.box("walls", w=w, d=d, h=eave)
    roof = s3d.loft("gable_roof", s3d.station(z=eave-1, w=w, d=d, n=40), s3d.station(z=ridge, w=ridge_w, d=ridge_d, n=40))
    body = s3d.join(walls, roof)
    s3d.material(body, kind="plastic", color="#eee9dc", roughness=0.6)
    fin = s3d.at(sealing_strip(), y=-1, z=216)
    cap = s3d.at(screw_cap(), x=21, z=205.5)
    return s3d.group("carton_body", body, fin, cap)


def sealing_strip(w=2.5, d=78, h=13.8, rounding=1):
    fin = s3d.box("seal", w=w, d=d, h=h)
    fin = s3d.fillet(fin, r=rounding)
    s3d.material(fin, kind="plastic", color="#eee9dc", roughness=0.6)
    return s3d.group("sealing_strip", fin)


def screw_cap(d=20, h=8, tilt=22.5):
    cap = s3d.cylinder("cap", d=d, h=h)
    cap = s3d.at(cap, ry=tilt)
    s3d.material(cap, kind="plastic", color="#faf7ed", roughness=0.4)
    return s3d.group("screw_cap", cap)
