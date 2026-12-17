# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-environment_floor_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "environment_floor_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/environment_floor_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet():
    """The whole sheet: its base and the parts on it, in the world, in millimetres."""
    square_sheet_placed = s3d.at(square_sheet(), x=5.3, y=5.3)
    return s3d.assembly("sheet", square_sheet_placed)


def square_sheet(w=6000, d=6000, h=104.2):
    """A broad, flat square sheet in the XY plane with straight edges, sharp corners, and uniform thin thickness along Z."""
    return s3d.group("square_sheet_group", s3d.box("square_sheet", w, d, h))
