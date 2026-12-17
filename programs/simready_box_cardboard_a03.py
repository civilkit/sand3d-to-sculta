# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = solid_block()
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=699.4, d=509.9, h=521.2):
    """A single rectangular solid, longest along X, with flat faces and narrow even bevels softening all outer edges. No separate lid, base, or surface details."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
