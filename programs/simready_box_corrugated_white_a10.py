# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = solid_block()
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=403.1, d=409.2, h=416.8):
    """A plain rectangular block with six flat faces and sharp, straight edges, aligned with the world axes. Its nearly cubic proportions follow the measured dimensions; no surface lines or specks are included."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
