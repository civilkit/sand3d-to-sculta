# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-medicine_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "medicine_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/medicine_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    rectangular_body_placed = s3d.at(rectangular_body(), z=0.1)
    return s3d.assembly("block", rectangular_body_placed)


def rectangular_body(w=34.9, d=85, h=150.5):
    """A single upright rectangular block with flat faces, square corners, and straight edges. Its broad faces run along Y and Z, and its shallow thickness runs along X."""
    return s3d.group("rectangular_body_group", s3d.box("rectangular_body", w, d, h))
