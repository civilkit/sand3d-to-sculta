# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tape_safety_yellow_black_10m10cm_e05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tape_safety_yellow_black_10m10cm_e05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tape_safety_yellow_black_10m10cm_e05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    """The whole bar: its base and the parts on it, in the world, in millimetres."""
    straight_bar_placed = s3d.at(straight_bar(), x=5062, y=12.9)
    return s3d.assembly("bar", straight_bar_placed)


def straight_bar(w=100, d=10000, h=1):
    """An extremely long rectangular strip along Y, with constant width along X and constant thickness along Z. Its sides are parallel and its ends plain and square; grey steel."""
    return s3d.group("straight_bar_group", s3d.box("straight_bar", w, d, h))
