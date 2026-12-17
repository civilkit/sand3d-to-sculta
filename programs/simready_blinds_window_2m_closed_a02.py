# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_2m_closed_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_2m_closed_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_2m_closed_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def blind():
    """The whole blind: its base and the parts on it, in the world, in millimetres."""
    slat_panel_placed = s3d.at(slat_panel(), x=25, y=38.3, z=20)
    top_rail_placed = s3d.at(top_rail(), x=25.7, y=38.3, z=3400)
    bottom_rail_placed = s3d.at(bottom_rail(), x=24, y=38.3)
    vertical_strips_placed = s3d.at(vertical_strips(), x=22, y=38.3, z=15)
    return s3d.assembly("blind", slat_panel_placed, top_rail_placed, bottom_rail_placed, vertical_strips_placed)


def slat_panel(w=29, d=1886, h=3400):
    """Closely spaced horizontal slats span Y and stack evenly along Z. Each slat has a shallow stepped profile across X, with aligned ends forming straight vertical sides."""
    return s3d.group("slat_panel_group", s3d.box("slat_panel", w, d, h))


def top_rail(w=54.4, d=1892, h=60):
    """A slim rectangular head rail spans Y above the slats, projecting slightly beyond their ends and depth."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))


def bottom_rail(w=49, d=1886, h=30):
    """A shallow rectangular bottom rail spans Y and closes the lower edge of the blind."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def vertical_strips(w=44, d=1095, h=3400):
    """Two narrow vertical strips run along Z over the slats, inset equally from the Y ends. Their shallow bands follow the front and rear surfaces of the slat stack."""
    return s3d.group("vertical_strips_group", s3d.box("vertical_strips", w, d, h))
