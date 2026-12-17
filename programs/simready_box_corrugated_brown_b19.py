# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b19).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b19" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b19, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.2)
    return s3d.assembly("carton", box_body_placed)


def box_body(w=299.4, d=467.4, h=302.1):
    """A closed rectangular cardboard box with its long dimension along Y. Its flat top and bottom meet the upright sides at straight, sharp, flush edges, with no logos, lettering, or surface seams."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
