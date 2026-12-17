# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a36).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a36" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a36, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("carton", box_body_placed)


def box_body(w=222.2, d=297.2, h=203.7):
    """A closed rectangular cardboard box with flat faces, straight edges, and square corners. Its flush top and bottom span X and Y, with the longer dimension along Y."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
