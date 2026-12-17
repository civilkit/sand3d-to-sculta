# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tape_safety_yellow_4m5cm_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tape_safety_yellow_4m5cm_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tape_safety_yellow_4m5cm_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def strip():
    """The whole strip: its base and the parts on it, in the world, in millimetres."""
    flat_strip_placed = s3d.at(flat_strip(), x=2000, y=-25)
    return s3d.assembly("strip", flat_strip_placed)


def flat_strip(w=4000, d=50, h=1):
    """A single straight rectangular metal strip extending along X, with constant width and thickness, parallel edges, and plain flat ends."""
    return s3d.group("flat_strip_group", s3d.box("flat_strip", w, d, h))
