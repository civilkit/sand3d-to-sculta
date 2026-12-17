# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cube_brown_b04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cube_brown_b04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cube_brown_b04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    closed_box_placed = s3d.at(closed_box(), x=-0.3, y=-0.1)
    return s3d.assembly("box", closed_box_placed)


def closed_box(w=259, d=260.1, h=262.2):
    """A nearly cubic closed box with broad flat faces, straight vertical corners, and very slightly softened edges. Its flat top meets the sides flush, with no projecting lid or rim."""
    return s3d.group("closed_box_group", s3d.box("closed_box", w, d, h))
