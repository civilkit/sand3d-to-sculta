# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tape_safety_yellow_12m10cm_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tape_safety_yellow_12m10cm_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tape_safety_yellow_12m10cm_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def strip():
    """The whole strip: its base and the parts on it, in the world, in millimetres."""
    slender_strip_placed = s3d.at(slender_strip(), x=6003, y=-48.6, z=0.2)
    return s3d.assembly("strip", slender_strip_placed)


def slender_strip(w=12000, d=97.2, h=0.8):
    """A single straight, extremely slender flat strip running along X, with uniform thickness and an unbroken outline from end to end."""
    return s3d.group("slender_strip_group", s3d.box("slender_strip", w, d, h))
