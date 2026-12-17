# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(carton_body(), x=-0.4773)
    return s3d.assembly("carton", body)


def carton_body(w=81.73, d=81.73, shoulder=225.8, peak=248):
    outline = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, shoulder), (0, peak), (-w/2, shoulder)])
    body = s3d.at(s3d.extrude("paperboard", outline, h=d, both=True), rx=90)
    s3d.material(body, kind="plastic", color="#f2eee2", roughness=0.7)
    ridge = s3d.at(ridge_seal(), z=peak-2)
    cap = s3d.at(screw_cap(), x=19.5, z=237.4, ry=28.5)
    return s3d.group("carton_body", body, ridge, cap)


def ridge_seal(w=1.5, d=81.73, h=18.7):
    seal = s3d.box("seal", w=w, d=d, h=h)
    s3d.material(seal, kind="plastic", color="#f2eee2", roughness=0.7)
    return s3d.group("ridge_seal", seal)


def screw_cap(d=27, h=13, ring_d=29, ring_h=2):
    base = s3d.cylinder("base_ring", d=ring_d, h=ring_h)
    lid = s3d.at(s3d.cylinder("cap", d=d, h=h), z=ring_h/2)
    cap = s3d.join(base, lid)
    s3d.material(cap, kind="plastic", color="#f8f8ef", roughness=0.35)
    return s3d.group("screw_cap", cap)
