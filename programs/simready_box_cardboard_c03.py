# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_c03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_c03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_c03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("block", box_body_placed)


def box_body(w=513.2, d=510.6, h=259.7):
    """A solid squat rectangular block with a nearly square horizontal top and flat vertical sides. Narrow bevels soften its perimeter and upright corners while keeping the broad faces uninterrupted."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
