# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_b26).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_b26" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_b26, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), y=0.5)
    return s3d.assembly("carton", box_body_placed)


def box_body(w=252.6, d=365.7, h=253):
    """A plain rectangular cardboard carton with sharp corners and flush flat faces. Its long dimension follows Y, with a broad flat top and narrower ends normal to Y; no graphics or surface lines are modelled."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
