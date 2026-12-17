# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b15).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b15" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b15, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.6)
    return s3d.assembly("box", box_body_placed)


def box_body(w=512.6, d=628.1, h=227.5):
    """A low, broad rectangular box with a flat horizontal top, straight vertical sides, and sharp square corners. The top is flush with the sides, with no overhang or added surface details."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
