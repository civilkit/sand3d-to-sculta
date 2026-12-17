# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_boxedFood_j01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_boxedFood_j01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_boxedFood_j01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    rectangular_block_placed = s3d.at(rectangular_block(), x=-0.5, y=-0.5)
    return s3d.assembly("block", rectangular_block_placed)


def rectangular_block(w=60.1, d=150.7, h=180.1):
    """A single solid upright rectangular block with flat faces and square edges. Its shallow dimension runs along X, its width along Y, and its height along Z."""
    return s3d.group("rectangular_block_group", s3d.box("rectangular_block", w, d, h))
