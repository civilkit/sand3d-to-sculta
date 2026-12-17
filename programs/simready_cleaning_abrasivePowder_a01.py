# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_abrasivePowder_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_abrasivePowder_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_abrasivePowder_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(cylindrical_body(), x=0, y=0, z=0)
    return s3d.assembly("canister", body)


def cylindrical_body(d=66.37, h=178.4, rim_width=1.7, recess=2.6, rounding=0.4):
    r = d / 2
    profile = s3d.poly([(0, recess), (r-rim_width, recess), (r-rim_width, rounding), (r-rounding, 0), (r, rounding), (r, h-rounding), (r-rounding, h), (r-rim_width, h-rounding), (r-rim_width, h-recess), (0, h-recess)], fillet=rounding)
    body = s3d.revolve("body", profile)
    s3d.material(body, kind="aluminium", color="#9b9c9d", roughness=0.4)
    return s3d.group("cylindrical_body", body)
