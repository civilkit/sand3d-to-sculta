# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_printer_white_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_printer_white_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_printer_white_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=-0.2)
    return s3d.assembly("box", box_body_placed)


def box_body(w=276.7, d=434.5, h=256):
    """A closed elongated rectangular box, with a flat flush top, straight vertical sides, and crisp square corners. Its long axis runs along Y."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
