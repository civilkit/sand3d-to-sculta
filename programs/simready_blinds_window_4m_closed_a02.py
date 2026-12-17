# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_4m_closed_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_4m_closed_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_4m_closed_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def screen():
    """The whole screen: its base and the parts on it, in the world, in millimetres."""
    panel_placed = s3d.at(panel(), z=26)
    bottom_rail_placed = s3d.at(bottom_rail(), x=1.2, y=-1.6)
    top_rail_placed = s3d.at(top_rail(), x=1.2, y=-1.6, z=3392)
    return s3d.assembly("screen", panel_placed, bottom_rail_placed, top_rail_placed)


def panel(w=27, d=3992, h=3420):
    """A flat rectangular metal sheet standing in the YZ plane. Narrow vertical ribs divide it into three broad central fields and narrower side strips; the perforations are omitted."""
    return s3d.group("panel_group", s3d.box("panel", w, d, h))


def bottom_rail(w=68.7, d=4002, h=46):
    """A continuous slim folded metal rail along Y, projecting beyond both faces and slightly beyond the sheet ends."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def top_rail(w=58, d=4002, h=80):
    """A continuous slim folded metal cap along Y with a deeper fascia and small projecting lip."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))
