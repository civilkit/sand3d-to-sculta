# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_board_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_board_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_board_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sign():
    """The whole sign: its base and the parts on it, in the world, in millimetres."""
    sign_panel_placed = s3d.at(sign_panel(), x=6, z=0.1)
    return s3d.assembly("sign", sign_panel_placed)


def sign_panel(w=12, d=1001, h=417.6):
    """A single thin rectangular sign panel in the YZ plane, with straight edges and square corners. The three flush bands form one continuous slab; lettering, arrows, and hairline seams are omitted."""
    return s3d.group("sign_panel_group", s3d.box("sign_panel", w, d, h))
