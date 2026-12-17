# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_boxedFood_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_boxedFood_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_boxedFood_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    base = s3d.at(body(), z=0)
    return s3d.assembly("box", base)


def body(w=76, d=126, h=42, r=6, bottom_r=1, lid_z=41):
    solid = s3d.extrude("body", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.fillet(solid, r=bottom_r, edges="bottom")
    s3d.material(solid, kind="painted_metal", color="#888b8d", roughness=0.35)
    cover = s3d.at(lid(), z=lid_z)
    return s3d.group("body_group", solid, cover)


def lid(w=77.7, d=127.8, h=7.74, r=6, roll=2.5, lower_r=0.7):
    solid = s3d.extrude("lid", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.fillet(solid, r=roll, edges="top")
    s3d.fillet(solid, r=lower_r, edges="bottom")
    s3d.material(solid, kind="painted_metal", color="#888b8d", roughness=0.35)
    return s3d.group("lid_group", solid)
