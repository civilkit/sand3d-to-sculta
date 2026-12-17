# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a20).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a20" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a20, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), y=-0.1)
    return s3d.assembly("box", box_body_placed)


def box_body(w=299, d=621.6, h=302.1):
    """A closed rectangular box elongated along Y, with flat top and bottom, straight vertical sides, and square ends. All faces meet flush at crisp corners."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
