# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_boxedFood_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_boxedFood_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_boxedFood_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    rectangular_slab_placed = s3d.at(rectangular_slab(), y=-0.1)
    return s3d.assembly("slab", rectangular_slab_placed)


def rectangular_slab(w=61.2, d=213.1, h=212.4):
    """A solid upright rectangular slab with flat faces and sharp straight edges. Its thickness runs along X, and its broad nearly square faces lie in the YZ plane."""
    return s3d.group("rectangular_slab_group", s3d.box("rectangular_slab", w, d, h))
