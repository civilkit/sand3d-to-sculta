# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_4m_open_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_4m_open_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_4m_open_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def screen():
    """The whole screen: its base and the parts on it, in the world, in millimetres."""
    infill_placed = s3d.at(infill(), x=-26, z=79.5)
    bottom_rail_placed = s3d.at(bottom_rail(), x=-22.8, z=-4.5)
    top_rail_placed = s3d.at(top_rail(), x=-26, z=2481.5)
    vertical_strips_placed = s3d.at(vertical_strips(), x=-26, z=79.5)
    return s3d.assembly("screen", infill_placed, bottom_rail_placed, top_rail_placed, vertical_strips_placed)


def infill(w=24, d=3993, h=2405):
    """A flat, thin rectangular metal screen in the YZ plane, with its broad faces normal to X. Fine perforations and surface texture are omitted."""
    return s3d.group("infill_group", s3d.box("infill", w, d, h))


def bottom_rail(w=61.7, d=3999, h=87):
    """A narrow straight metal rail running the full Y span, projecting slightly beyond both faces of the infill."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def top_rail(w=53, d=3999, h=87):
    """A narrow straight metal cap running the full Y span, with a slight projection beyond the infill."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))


def vertical_strips(w=50, d=3215, h=2405):
    """Four slim metal strips extend vertically between the rails at Y positions -1589, -527, 527, and 1589 mm. They wrap across the thin screen depth and divide its broad surface into tall bays."""
    return s3d.group("vertical_strips_group", s3d.box("vertical_strips", w, d, h))
