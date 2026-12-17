# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_2m_open_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_2m_open_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_2m_open_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def blind():
    """The whole blind: its base and the parts on it, in the world, in millimetres."""
    top_rail_placed = s3d.at(top_rail(), x=2.3, y=38.3, z=3407)
    slat_field_placed = s3d.at(slat_field(), x=2.3, y=38.3, z=22)
    bottom_rail_placed = s3d.at(bottom_rail(), x=1, y=38.3)
    suspension_strip_placed = s3d.at(suspension_strip(), x=2.3, y=-499, z=22)
    suspension_strip_second_placed = s3d.at(suspension_strip_second(), x=2.3, y=575, z=22)
    return s3d.assembly("blind", top_rail_placed, slat_field_placed, bottom_rail_placed, suspension_strip_placed, suspension_strip_second_placed)


def top_rail(w=54.4, d=1892, h=53):
    """Straight, square-ended head rail extending along Y, slightly beyond the slats. Its shallow rectangular housing caps the hanging blind."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))


def slat_field(w=49, d=1886, h=3390):
    """Closely spaced horizontal slats extend along Y in a tall stack along Z, with aligned ends. Each slat has a shallow bowed cross-section across X and a repeated thin edge profile."""
    return s3d.group("slat_field_group", s3d.box("slat_field", w, d, h))


def bottom_rail(w=49, d=1886, h=25):
    """Slim rectangular bottom rail extends along Y and keeps the bottom outline straight."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def suspension_strip(w=50, d=19, h=3390):
    """Narrow vertical suspension strip at the first inset position along Y, running down both faces of the slat stack."""
    return s3d.group("suspension_strip_group", s3d.box("suspension_strip", w, d, h))


def suspension_strip_second(w=50, d=19, h=3390):
    """Matching narrow vertical suspension strip at the second inset position along Y, running down both faces of the slat stack."""
    return s3d.group("suspension_strip_second_group", s3d.box("suspension_strip_second", w, d, h))
