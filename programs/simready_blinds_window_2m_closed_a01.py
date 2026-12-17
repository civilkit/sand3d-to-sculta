# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_2m_closed_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_2m_closed_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_2m_closed_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    """The whole panel: its base and the parts on it, in the world, in millimetres."""
    main_panel_placed = s3d.at(main_panel(), x=25, y=39)
    top_rail_placed = s3d.at(top_rail(), x=26.6, y=39.8, z=387.3)
    return s3d.assembly("panel", main_panel_placed, top_rail_placed)


def main_panel(w=50, d=1886, h=364):
    """A long rectangular panel extending along Y, with broad flat vertical faces and square ends. A slim projecting bottom lip runs its full length."""
    return s3d.group("main_panel_group", s3d.box("main_panel", w, d, h))


def top_rail(w=59, d=1893, h=55.4):
    """A continuous rectangular rail extending along Y, nearly flush with the panel ends. Its underside sits above the panel with a narrow open gap."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))
