# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_b33).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_b33" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_b33, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("carton", box_body_placed)


def box_body(w=201.1, d=199.6, h=154.3):
    """A closed, squat square cardboard box with broad flat faces, sharp square corners, and straight vertical walls. Its flat top is flush with the walls, without a projecting lid or rim."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
