# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cube_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cube_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cube_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cube():
    """The whole cube: its base and the parts on it, in the world, in millimetres."""
    block_placed = s3d.at(block(), x=0.1, y=0.4)
    return s3d.assembly("cube", block_placed)


def block(w=413.2, d=413.6, h=417.7):
    """A single continuous solid with flat square faces, straight axis-aligned edges, and sharp corners. Plain neutral grey, without seams or surface markings."""
    return s3d.group("block_group", s3d.box("block", w, d, h))
