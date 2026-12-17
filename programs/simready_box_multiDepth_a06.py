# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def case():
    """The whole case: its base and the parts on it, in the world, in millimetres."""
    case_body_placed = s3d.at(case_body(), z=1)
    return s3d.assembly("case", case_body_placed)


def case_body(w=202, d=357, h=154):
    """A broad rectangular box with a flat top, straight vertical sides, and slightly softened corners. Two shallow horizontal grooves wrap around its perimeter at heights of approximately 57 and 96 mm, separating deep upper and lower bands from a narrower middle band while retaining a continuous body."""
    return s3d.group("case_body_group", s3d.box("case_body", w, d, h))
