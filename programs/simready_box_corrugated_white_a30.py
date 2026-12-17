# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_a30).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_a30" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_a30, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    """The whole enclosure: its base and the parts on it, in the world, in millimetres."""
    case_body_placed = case_body()
    lid_placed = s3d.at(lid(), z=99.6)
    return s3d.assembly("enclosure", case_body_placed, lid_placed)


def case_body(w=230, d=303, h=100):
    """A broad, low rectangular enclosure with straight vertical walls and crisp square corners. Its longer dimension runs along Y."""
    return s3d.group("case_body_group", s3d.box("case_body", w, d, h))


def lid(w=231.7, d=304.6, h=3.8):
    """A thin flat rectangular lid, nearly flush with the walls, with a very slight overhang."""
    return s3d.group("lid_group", s3d.box("lid", w, d, h))
