# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("box", box_body_placed)


def box_body(w=403.1, d=409.4, h=416.8):
    """A nearly cubic solid with flat rectangular faces, straight vertical sides, and crisp corners. Its flush top is parallel to the XY plane, with no overhang or surface details."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
