# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-grid_ceiling_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "grid_ceiling_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/grid_ceiling_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tray():
    """The whole tray: its base and the parts on it, in the world, in millimetres."""
    recessed_plate_placed = s3d.at(recessed_plate(), y=-0.3, z=0.2)
    return s3d.assembly("tray", recessed_plate_placed)


def recessed_plate(w=1000, d=168, h=9.6):
    """A long, narrow rectangular plate extending along X, with square corners and straight edges. Its broad recessed flat face is surrounded on all four sides by a continuous low raised rim."""
    return s3d.group("recessed_plate_group", s3d.box("recessed_plate", w, d, h))
