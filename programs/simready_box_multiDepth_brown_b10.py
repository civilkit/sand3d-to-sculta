# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_brown_b10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_brown_b10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_brown_b10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def grooved_box():
    """The whole grooved_box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("grooved_box", box_body_placed)


def box_body(w=304, d=457, h=306):
    """A squat rectangular box with straight vertical walls, crisp corners, and a flat top. Three shallow horizontal grooves wrap continuously around all four walls at approximately z=154, 205, and 256 mm; a narrow shallow channel runs along Y near the middle of the top."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
