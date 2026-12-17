# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_brown_b07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_brown_b07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_brown_b07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    lid_placed = s3d.at(lid(), z=236)
    return s3d.assembly("carton", box_body_placed, lid_placed)


def box_body(w=250, d=253, h=238):
    """Nearly cubic closed cardboard box with flat upright sides and crisp corners. A narrow recessed shoulder beneath the lid forms the shallow horizontal seam."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))


def lid(w=251.1, d=254.2, h=16.1):
    """Flat rectangular cardboard lid aligned closely with the sides, with a thin edge band and only a minimal overhang. Its top is plain, without printing or flap lines."""
    return s3d.group("lid_group", s3d.box("lid", w, d, h))
