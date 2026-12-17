# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chocolate_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chocolate_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chocolate_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    panel_placed = panel()
    return s3d.assembly("slab", panel_placed)


def panel(w=8.9, d=79.3, h=133.1):
    """A plain rectangular slab with flat parallel broad faces in the YZ plane, straight edges, and square corners. Its small thickness runs along X."""
    return s3d.group("panel_group", s3d.box("panel", w, d, h))
