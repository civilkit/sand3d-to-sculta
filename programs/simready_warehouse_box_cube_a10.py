# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-warehouse_box_cube_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "warehouse_box_cube_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/warehouse_box_cube_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    """The whole box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    return s3d.assembly("box", box_body_placed)


def box_body(w=903.1, d=918.8, h=921.6):
    """A closed, nearly cubical box with a flat top and straight vertical sides aligned with the world axes. All six faces form a continuous flush outline with sharp corners, without strips or surface marks."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
