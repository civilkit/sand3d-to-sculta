# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cube_white_b04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cube_white_b04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cube_white_b04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cube():
    """The whole cube: its base and the parts on it, in the world, in millimetres."""
    body_placed = s3d.at(body(), x=-0.1, z=0.9)
    return s3d.assembly("cube", body_placed)


def body(w=259.3, d=260.3, h=261.4):
    """A compact, nearly cubic grey box with square, flat faces and straight edges softened very slightly at the corners. All faces meet flush, without a projecting lid or base."""
    return s3d.group("body_group", s3d.box("body", w, d, h))
