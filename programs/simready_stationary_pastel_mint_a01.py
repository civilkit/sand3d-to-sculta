# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationary_pastel_mint_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationary_pastel_mint_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationary_pastel_mint_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    body = s3d.at(solid_bar(), z=0.02)
    return s3d.assembly("bar", body)


def solid_bar(w=86.36, d=14.55, h=12.58, edge_r=0.7):
    body = s3d.box("bar_body", w=w, d=d, h=h)
    body = s3d.fillet(body, r=edge_r)
    s3d.material(body, kind="steel", color="#77797a", roughness=0.65)
    return s3d.group("solid_bar", body)
