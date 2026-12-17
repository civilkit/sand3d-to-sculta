# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_boxedFood_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_boxedFood_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_boxedFood_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    part = s3d.at(rounded_slab(), x=0, y=0, z=0)
    return s3d.assembly("slab", part)


def rounded_slab(w=18.55, d=149.9, h=77.08, r=6):
    solid = s3d.extrude("slab_body", s3d.rect(w=d, d=h, r=r), h=w)
    solid = s3d.at(solid, x=-w / 2, z=h / 2, rx=90, rz=90)
    s3d.material(solid, "plastic", color="#888888", roughness=0.65)
    return s3d.group("rounded_slab", solid)
