# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_b22).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_b22" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_b22, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    carton_placed = carton()
    return s3d.assembly("box", carton_placed)


def carton(w=300.5, d=414.5, h=304.6):
    """A closed rectangular box with broad flat faces, straight vertical sides, and crisp square corners. The flat top is flush with the sides, with no projecting lid, raised border, lettering, emblem, or seams."""
    return s3d.group("carton_group", s3d.box("carton", w, d, h))
