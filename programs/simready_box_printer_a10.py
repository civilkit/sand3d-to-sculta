# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_printer_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_printer_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_printer_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("box", box_body_placed)


def box_body(w=280.8, d=435.9, h=156.9):
    """A closed rectangular box with a broad flat top flush with straight vertical sides. Its longer horizontal axis follows Y, with crisp square corners and no overhang or surface details."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
