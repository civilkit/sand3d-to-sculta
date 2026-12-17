# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_printer_brown_b10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_printer_brown_b10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_printer_brown_b10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("box", box_body_placed)


def box_body(w=280.8, d=435.9, h=156.6):
    """A low rectangular box with flat top and bottom, straight vertical walls, and crisp square corners. Its long direction runs along Y; the top follows the body outline without an overhang or a thick lid."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
