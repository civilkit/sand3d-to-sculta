# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cube():
    """The whole cube: its base and the parts on it, in the world, in millimetres."""
    block_placed = s3d.at(block(), z=1.2)
    return s3d.assembly("cube", block_placed)


def block(w=510.3, d=509.9, h=520.7):
    """A single solid, nearly cubic block with a flat square top and straight vertical sides aligned with the world axes. Very narrow bevels soften all edges while retaining crisp corners."""
    return s3d.group("block_group", s3d.box("block", w, d, h))
