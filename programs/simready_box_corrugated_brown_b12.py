# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b12).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b12" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b12, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    top_lid_placed = s3d.at(top_lid(), z=502)
    return s3d.assembly("carton", box_body_placed, top_lid_placed)


def box_body(w=510, d=520, h=504):
    """A nearly cubic carton with flat upright walls and crisp corners. Its rectangular footprint follows the world X and Y axes."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))


def top_lid(w=512, d=522, h=15):
    """A flat rectangular lid closely aligned with the walls, with a thin projecting perimeter lip and a narrow recessed seam beneath it."""
    return s3d.group("top_lid_group", s3d.box("top_lid", w, d, h))
