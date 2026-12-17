# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(canister_body(), x=0, y=0, z=0)
    return s3d.assembly("canister", body)


def canister_body(d=72.76, h=112.9, body_d=71.4, band_h=4.8, recess=4, bottom_r=32, rim_inner=34.3, bead_r=31.4, step_r=29, center_r=25.5, rim_drop=1.8, step_drop=2.9):
    r = d / 2
    wall_r = body_d / 2
    profile = s3d.poly([(0, recess), (bottom_r, recess), (r-rim_drop, 0), (r, 0), (r, band_h), (wall_r, band_h), (wall_r, h-band_h), (r, h-band_h), (r, h), (rim_inner, h), (rim_inner, h-rim_drop), (bead_r, h-rim_drop/2), (step_r, h-step_drop), (center_r, h-step_drop), (center_r, h-recess), (0, h-recess)])
    body = s3d.revolve("can_shell", profile)
    s3d.material(body, kind="painted_metal", color="#92928c", roughness=0.4)
    return s3d.group("canister_body", body)