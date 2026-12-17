# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_b03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_b03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_b03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cube():
    """The whole cube: its base and the parts on it, in the world, in millimetres."""
    rounded_block_placed = rounded_block()
    return s3d.assembly("cube", rounded_block_placed)


def rounded_block(w=510.3, d=509.9, h=520.7):
    """A solid near-cube aligned with the world axes, with six flat faces and square corners softened by very slight edge rounding. Finished in neutral grey."""
    return s3d.group("rounded_block_group", s3d.box("rounded_block", w, d, h))
