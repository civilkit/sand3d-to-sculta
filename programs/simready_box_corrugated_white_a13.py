# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a13).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a13" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a13, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cube():
    """The whole cube: its base and the parts on it, in the world, in millimetres."""
    block_placed = s3d.at(block(), x=0.1, y=0.1)
    return s3d.assembly("cube", block_placed)


def block(w=610.1, d=616.2, h=610):
    """A single solid, nearly cubic block with flat faces aligned to the world axes, straight edges, and sharp corners. Its surface is plain grey, without lines or specks."""
    return s3d.group("block_group", s3d.box("block", w, d, h))
