# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tape_safety_white_2m10cm_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tape_safety_white_2m10cm_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tape_safety_white_2m10cm_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def strip():
    """The whole strip: its base and the parts on it, in the world, in millimetres."""
    flat_strip_placed = s3d.at(flat_strip(), x=1000, y=-50)
    return s3d.assembly("strip", flat_strip_placed)


def flat_strip(w=2000, d=100, h=1):
    """A single thin rectangular metal strip with straight parallel sides and square-cut ends. Its length follows X, width follows Y, and thickness follows Z."""
    return s3d.group("flat_strip_group", s3d.box("flat_strip", w, d, h))
