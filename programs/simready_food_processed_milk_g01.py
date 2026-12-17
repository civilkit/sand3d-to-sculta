# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(carton_body(), x=-0.5076, y=-0.008722, z=0)
    return s3d.assembly("carton", body)


def carton_body(w=80, d=80, h=139, eave=103, edge_r=1):
    profile = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, eave), (0, h), (-w/2, eave)])
    body = s3d.extrude("carton_body", profile, h=d)
    body = s3d.fillet(body, r=edge_r)
    body = s3d.at(body, y=d/2, rx=90)
    s3d.material(body, "plastic", color="#ddd8c7", roughness=0.65)
    seal = s3d.at(ridge_strip(), z=h-3)
    return s3d.group("carton_body", body, seal)


def ridge_strip(w=2.5, d=80, h=11, r=1):
    strip = s3d.box("ridge_strip", w=w, d=d, h=h)
    strip = s3d.fillet(strip, r=r)
    s3d.material(strip, "plastic", color="#ddd8c7", roughness=0.65)
    return s3d.group("ridge_strip", strip)
