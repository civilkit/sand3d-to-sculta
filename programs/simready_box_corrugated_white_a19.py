# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a19).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a19" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a19, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.2, y=-0.1)
    return s3d.assembly("box", box_body_placed)


def box_body(w=299.4, d=467.5, h=302.1):
    """A plain solid rectangular box with flat faces and straight, square edges. Its long dimension follows Y; the top and sides are flush, without a projecting lid, seams, or markings."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
