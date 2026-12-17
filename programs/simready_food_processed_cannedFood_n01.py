# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(cylindrical_body(), x=0, y=0, z=0)
    return s3d.assembly("canister", body)


def cylindrical_body(d=93, h=100.2, rim_d=94.2, rim_h=1.2):
    body = s3d.cylinder("body", d=d, h=h)
    lower = s3d.cylinder("lower_rim", d=rim_d, h=rim_h)
    upper = s3d.at(s3d.cylinder("upper_rim", d=rim_d, h=rim_h), z=h-rim_h)
    body = s3d.join(body, lower, upper)
    s3d.material(body, kind="painted_metal", color="#808080", roughness=0.45)
    return s3d.group("cylindrical_body", body)
