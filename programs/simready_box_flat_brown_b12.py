# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b12).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b12" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b12, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    """The whole enclosure: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("enclosure", box_body_placed)


def box_body(w=560.2, d=577.2, h=205.3):
    """A broad rectangular enclosure with straight vertical walls and nearly square corners. Its flat top has a narrow shallow groove running along Y near the middle of X, and its side walls have a subtle horizontal step near the bottom without an overhanging lid."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
