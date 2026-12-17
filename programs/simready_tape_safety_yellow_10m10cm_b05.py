# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tape_safety_yellow_10m10cm_b05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tape_safety_yellow_10m10cm_b05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tape_safety_yellow_10m10cm_b05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def strip():
    """The whole strip: its base and the parts on it, in the world, in millimetres."""
    straight_bar_placed = s3d.at(straight_bar(), x=5000, y=-50)
    return s3d.assembly("strip", straight_bar_placed)


def straight_bar(w=10000, d=100, h=1):
    """A single straight rectangular strip extending along X, with uniform width along Y and thickness along Z. Its ends are plain, flat, and blunt."""
    return s3d.group("straight_bar_group", s3d.box("straight_bar", w, d, h))
