# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cube_a09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cube_a09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cube_a09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = s3d.at(solid_block(), x=0.2)
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=772.1, d=764.3, h=773.8):
    """A nearly cubic block with flat sides, square corners, and crisp edges along the world axes. A narrow shallow channel crosses the top along Y near the middle of X."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
