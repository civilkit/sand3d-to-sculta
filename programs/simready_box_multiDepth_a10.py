# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banded_box():
    """The whole banded_box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.4, y=2.7)
    return s3d.assembly("banded_box", box_body_placed)


def box_body(w=305, d=458, h=306):
    """A squat rectangular box with flat top, straight sides, and nearly sharp square corners. Three shallow horizontal grooves wrap continuously around all four sides at heights approximately 153, 204, and 255 mm, leaving three equally tall upper bands flush with the deeper lower body."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
