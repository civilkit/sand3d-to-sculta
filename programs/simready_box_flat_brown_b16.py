# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b16).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b16" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b16, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel_box():
    """The whole panel_box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.1)
    return s3d.assembly("panel_box", box_body_placed)


def box_body(w=509.5, d=610.3, h=165.6):
    """A low rectangular box with straight vertical walls, nearly square corners, and two coplanar broad top areas. A narrow shallow recessed strip runs along Y across the full depth of the top, close to X = 0."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
