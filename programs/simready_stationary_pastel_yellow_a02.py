# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationary_pastel_yellow_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationary_pastel_yellow_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationary_pastel_yellow_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    placed = s3d.at(solid_bar(), x=0, y=0, z=0.02)
    return s3d.assembly("bar", placed)


def solid_bar(w=86.59, d=14.6, h=12.62, edge_r=0.8):
    solid = s3d.box("bar_stock", w=w, d=d, h=h)
    solid = s3d.fillet(solid, r=edge_r)
    s3d.material(solid, kind="steel", color="#808080", roughness=0.75)
    return s3d.group("solid_bar", solid)
