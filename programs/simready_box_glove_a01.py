# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_glove_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_glove_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_glove_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    rectangular_block_placed = rectangular_block()
    return s3d.assembly("block", rectangular_block_placed)


def rectangular_block(w=178.2, d=117.2, h=56.3):
    """A single plain rectangular solid with flat faces, straight edges, and square corners. Its longest dimension runs along X and its shallowest dimension along Z."""
    return s3d.group("rectangular_block_group", s3d.box("rectangular_block", w, d, h))
