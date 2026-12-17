# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationary_pastel_blue_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationary_pastel_blue_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationary_pastel_blue_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    placed = s3d.at(solid_bar(), x=0, y=0, z=0)
    return s3d.assembly("bar", placed)


def solid_bar(w=85.98, d=14.5, h=12.5, radius=0.9):
    body = s3d.box("solid_bar", w=w, d=d, h=h)
    body = s3d.fillet(body, r=radius)
    s3d.material(body, kind="steel", color="#808080", roughness=0.75)
    return s3d.group("solid_bar_group", body)
