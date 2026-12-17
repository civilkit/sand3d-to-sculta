# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_c02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_c02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_c02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), z=1.2)
    lid_placed = s3d.at(lid(), z=254)
    return s3d.assembly("box", box_body_placed, lid_placed)


def box_body(w=513.2, d=510.6, h=254):
    """A squat square solid with straight vertical sides and subtly rounded corners and bottom edges."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))


def lid(w=512, d=510, h=7):
    """A broad flat lid flush with the sides, with slightly softened perimeter edges and a thin recessed seam immediately beneath it."""
    return s3d.group("lid_group", s3d.box("lid", w, d, h))
