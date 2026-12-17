# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b20).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b20" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b20, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    closed_box_placed = s3d.at(closed_box(), x=0.3)
    return s3d.assembly("box", closed_box_placed)


def closed_box(w=299.7, d=621.6, h=302.2):
    """A closed rectangular box with broad flat faces and crisp corners. Its long axis follows Y, with square-looking ends perpendicular to Y and a flush flat top."""
    return s3d.group("closed_box_group", s3d.box("closed_box", w, d, h))
