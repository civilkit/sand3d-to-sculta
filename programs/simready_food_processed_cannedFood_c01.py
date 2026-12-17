# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(cylinder_body(), x=-0.9571, y=-0.7587, z=0.03)
    return s3d.assembly("canister", body)


def cylinder_body(d=78, h=125.1, rim_d=79.83, rim_t=1, inset=3, bottom_inset=3):
    r = d / 2
    outer = rim_d / 2
    body = s3d.revolve("canister_skin", s3d.poly([(0, bottom_inset), (r-rim_t, bottom_inset), (r-rim_t, 0), (r, 0), (r, h-inset), (outer, h-rim_t), (outer, h), (outer-rim_t, h), (outer-rim_t, h-inset), (0, h-inset)]))
    s3d.material(body, kind="aluminium", color="#e6e6e6", roughness=0.45)
    return s3d.group("cylinder_body", body)
