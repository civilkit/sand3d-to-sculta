# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a12).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a12" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a12, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    """The whole enclosure: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=-1.7, y=3.6)
    return s3d.assembly("enclosure", box_body_placed)


def box_body(w=560.2, d=577.2, h=205.3):
    """A broad rectangular box with straight vertical sides, crisp corners, and a flush flat top. A narrow recessed channel runs along Y near the middle of the top; a shallow stepped band follows the bottom perimeter without appreciably widening the outline."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
