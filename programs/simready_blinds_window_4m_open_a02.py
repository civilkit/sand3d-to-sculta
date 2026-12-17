# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_4m_open_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_4m_open_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_4m_open_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    """The whole panel: its base and the parts on it, in the world, in millimetres."""
    panel_body_placed = s3d.at(panel_body(), x=0.9, y=0.2, z=-5)
    top_cap_placed = s3d.at(top_cap(), x=0.9, y=0.2, z=3378)
    return s3d.assembly("panel", panel_body_placed, top_cap_placed)


def panel_body(w=49, d=3993, h=3398):
    """A broad upright rectangular metal panel in the YZ plane, with flat faces and straight parallel edges. Its thickness runs along X."""
    return s3d.group("panel_body_group", s3d.box("panel_body", w, d, h))


def top_cap(w=61.7, d=3999, h=82):
    """A slim continuous raised metal cap along Y, projecting slightly beyond both ends of the panel and beyond both faces."""
    return s3d.group("top_cap_group", s3d.box("top_cap", w, d, h))
