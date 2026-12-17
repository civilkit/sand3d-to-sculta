# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b21).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b21" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b21, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    body_placed = body()
    return s3d.assembly("block", body_placed)


def body(w=300, d=384, h=253):
    """A plain rectangular block with a broad flat top, straight vertical sides, and sharp flush corners. Its longer horizontal dimension follows Y."""
    return s3d.group("body_group", s3d.box("body", w, d, h))
