# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = solid_block()
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=699.4, d=509.9, h=521.2):
    """A solid rectangular block with its longest dimension along X and height close to its Y depth. Flat continuous faces meet at subtly rounded outer edges and corners, without a lid or overhang."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
