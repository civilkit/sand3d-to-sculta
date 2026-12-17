# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a34).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a34" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a34, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("carton", box_body_placed)


def box_body(w=155, d=152, h=102.6):
    """A broad, squat rectangular cardboard box with a flat top and straight upright sides. Nearly sharp corners and flush faces form a continuous outline without a projecting lid."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
