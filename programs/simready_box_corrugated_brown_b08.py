# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), y=0.1, z=0.1)
    return s3d.assembly("box", box_body_placed)


def box_body(w=297.3, d=303.8, h=303.7):
    """A nearly cubic closed box with broad flat faces aligned to the world axes. Its straight edges are very slightly softened, and its flat top meets the sides flush without an overhang."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
