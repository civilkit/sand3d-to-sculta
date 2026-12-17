# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_j01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_j01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_j01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cylinder():
    body = s3d.at(cylindrical_body(), x=0, y=0, z=0)
    return s3d.assembly("cylinder", body)


def cylindrical_body(d=71.31, h=110.2, recess_d=63, recess_depth=2.5, slope=1):
    profile = s3d.poly([(0, 0), (d / 2, 0), (d / 2, h), (recess_d / 2 + slope, h), (recess_d / 2, h - recess_depth), (0, h - recess_depth)])
    body = s3d.revolve("body", profile)
    s3d.material(body, kind="plastic", color="#808080", roughness=0.55)
    return s3d.group("cylindrical_body", body)
