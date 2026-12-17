# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    carton_body_placed = s3d.at(carton_body(), x=0.5, y=0.4)
    return s3d.assembly("carton", carton_body_placed)


def carton_body(w=362.1, d=364.2, h=364.3):
    """A closed, nearly cubic cardboard box with six plain flat faces, straight edges, and sharp corners. Its flush top and bottom lie horizontally, with its sides aligned to the world axes."""
    return s3d.group("carton_body_group", s3d.box("carton_body", w, d, h))
