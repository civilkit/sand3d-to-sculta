# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_printer_white_b05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_printer_white_b05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_printer_white_b05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("box", box_body_placed)


def box_body(w=225.2, d=279.5, h=256.1):
    """A plain grey cardboard box with broad flat faces, a flat top, and crisp straight corners. Its top and sides form a single continuous rectangular block with no projecting lid or base."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
