# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_boxedFood_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_boxedFood_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_boxedFood_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    slab_body_placed = s3d.at(slab_body(), x=-0.2, z=0.4)
    return s3d.assembly("slab", slab_body_placed)


def slab_body(w=37.2, d=129.4, h=129.8):
    """A solid upright rectangular slab with flat uninterrupted faces, straight edges, and square corners. Its thickness runs along X, its width along Y, and its height along Z; finished in neutral grey plastic."""
    return s3d.group("slab_body_group", s3d.box("slab_body", w, d, h))
