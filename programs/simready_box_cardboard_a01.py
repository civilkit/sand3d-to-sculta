# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = s3d.at(solid_block(), z=0.1)
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=699.4, d=521.2, h=509.9):
    """A single solid rectangular block, longest along X, with broad flat faces. Slightly rounded edges and corners soften the boxy silhouette without adding seams or panels."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
