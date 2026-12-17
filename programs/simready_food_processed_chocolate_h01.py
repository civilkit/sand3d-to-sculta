# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chocolate_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chocolate_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chocolate_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    panel_placed = s3d.at(panel(), x=0, y=0, z=0)
    return s3d.assembly("slab", panel_placed)


def panel(w=10, d=80, h=165, bevel=0.5, overlap=0.2):
    solid = s3d.box("panel", w=w, d=d, h=h)
    solid = s3d.chamfer(solid, d=bevel, edges="bottom")
    s3d.material(solid, kind="painted_metal", color="#858585")
    cap = s3d.at(top_cap(), z=h-overlap)
    return s3d.group("panel_group", solid, cap)


def top_cap(w=10, d=80, h=5.2, bevel=0.5):
    solid = s3d.box("top_cap", w=w, d=d, h=h)
    solid = s3d.chamfer(solid, d=bevel, edges="top")
    s3d.material(solid, kind="painted_metal", color="#858585")
    return s3d.group("top_cap_group", solid)