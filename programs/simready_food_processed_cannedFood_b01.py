# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(cylindrical_body(), x=0, y=0, z=0)
    return s3d.assembly("canister", body)


def cylindrical_body(d=79, h=113.6, rim_d=80.42, rim_t=1.1, top_z=111, bottom_recess=3, foot_t=1.2):
    r = d / 2
    rim_r = rim_d / 2
    profile = s3d.poly([(0, bottom_recess), (r-foot_t, bottom_recess), (r-foot_t, 0), (r, 0), (r, top_z-rim_t), (rim_r, h-rim_t), (rim_r, h), (rim_r-rim_t, h), (rim_r-rim_t, top_z), (0, top_z)])
    body = s3d.revolve("canister_skin", profile)
    s3d.material(body, kind="aluminium", color="#929493", roughness=0.6)
    return s3d.group("cylindrical_body", body)
