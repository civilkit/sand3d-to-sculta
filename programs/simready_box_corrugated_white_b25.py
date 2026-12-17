# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_b25).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_b25" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_b25, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    carton_placed = carton()
    return s3d.assembly("box", carton_placed)


def carton(w=253, d=302.7, h=203.9):
    """A closed rectangular box with flat, straight sides and crisp square corners. Its flat top is flush with the sides, with no projecting lid."""
    return s3d.group("carton_group", s3d.box("carton", w, d, h))
