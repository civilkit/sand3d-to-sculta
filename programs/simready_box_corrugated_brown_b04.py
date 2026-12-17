# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    closed_top_placed = s3d.at(closed_top(), z=177)
    return s3d.assembly("carton", box_body_placed, closed_top_placed)


def box_body(w=181, d=181, h=178):
    """A near-cubic carton with square horizontal sections, straight vertical sides, and crisp corners. A shallow narrow stepped band runs around the sides just below the top."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))


def closed_top(w=182, d=182, h=3.6):
    """A flat square closure aligned with the walls, with a slight edge lip. A shallow straight join runs along Y through the centre of the top."""
    return s3d.group("closed_top_group", s3d.box("closed_top", w, d, h))
