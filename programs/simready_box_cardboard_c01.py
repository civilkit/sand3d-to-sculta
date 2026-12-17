# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = solid_block()
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=513.2, d=510.6, h=259.7):
    """A squat solid block with a broad flat rectangular top and straight vertical sides, aligned with the world axes. Narrow bevels soften its outer edges and corners; the top and bottom remain flush with the sides."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
