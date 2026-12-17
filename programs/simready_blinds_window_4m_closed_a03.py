# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_4m_closed_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_4m_closed_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_4m_closed_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def screen():
    """The whole screen: its base and the parts on it, in the world, in millimetres."""
    infill_placed = s3d.at(infill(), z=32)
    bottom_rail_placed = s3d.at(bottom_rail(), x=2, z=-5)
    top_rail_placed = s3d.at(top_rail(), x=2, z=2498)
    vertical_battens_placed = s3d.at(vertical_battens(), z=82)
    return s3d.assembly("screen", infill_placed, bottom_rail_placed, top_rail_placed, vertical_battens_placed)


def infill(w=16, d=3992, h=2500):
    """A flat, thin rectangular screen spanning the Y direction, upright in Z. Its surface is continuous, without the fine woven pattern."""
    return s3d.group("infill_group", s3d.box("infill", w, d, h))


def bottom_rail(w=60.8, d=3999, h=94):
    """A straight full-width rail with a slightly rounded rectangular section and shallow overhang on both faces of the infill."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def top_rail(w=60.8, d=3999, h=70):
    """A straight full-width rail parallel to the bottom rail, with a slightly rounded rectangular section."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))


def vertical_battens(w=36, d=3202, h=2420):
    """Four slim vertical battens at Y positions -1589, -527, 527, and 1589 mm divide the screen into three broad central bays and narrower end bays. Their shallow profiles stand proud of the infill on both faces."""
    return s3d.group("vertical_battens_group", s3d.box("vertical_battens", w, d, h))
