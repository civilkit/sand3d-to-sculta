# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationary_pastel_violet_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationary_pastel_violet_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationary_pastel_violet_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    placed = s3d.at(solid_bar(), x=0, y=0, z=0.022)
    return s3d.assembly("bar", placed)


def solid_bar(w=86.09, d=14.84, h=12.7, edge_r=0.85):
    body = s3d.box("bar_stock", w=w, d=d, h=h)
    body = s3d.fillet(body, r=edge_r)
    s3d.material(body, kind="steel", color="#777975", roughness=0.8)
    return s3d.group("solid_bar", body)
