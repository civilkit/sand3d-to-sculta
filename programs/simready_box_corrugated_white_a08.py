# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    body_placed = s3d.at(body(), x=0.2, y=0.4)
    return s3d.assembly("block", body_placed)


def body(w=296.8, d=303.1, h=303.2):
    """A plain nearly cubic solid with a flat rectangular top, straight vertical faces, and crisp corners. All faces are flush, without trim, feet, or surface detailing."""
    return s3d.group("body_group", s3d.box("body", w, d, h))
