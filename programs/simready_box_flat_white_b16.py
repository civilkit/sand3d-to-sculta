# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_white_b16).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_white_b16" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_white_b16, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel_box():
    """The whole panel_box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.4)
    return s3d.assembly("panel_box", box_body_placed)


def box_body(w=510, d=610.3, h=165.6):
    """A broad, low rectangular box with straight vertical sides, crisp corners, and a flush flat top. A narrow shallow channel runs along Y across the full top, near the middle of its X width, dividing the top into two broad panels."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
