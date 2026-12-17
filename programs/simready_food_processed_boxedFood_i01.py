# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_boxedFood_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_boxedFood_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_boxedFood_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    upright_slab_placed = s3d.at(upright_slab(), z=0.1)
    return s3d.assembly("slab", upright_slab_placed)


def upright_slab(w=37.2, d=129.4, h=130):
    """A single solid rectangular slab with flat faces, square corners, and sharp straight edges. Its broad face spans Y and Z, with uniform thickness along X."""
    return s3d.group("upright_slab_group", s3d.box("upright_slab", w, d, h))
