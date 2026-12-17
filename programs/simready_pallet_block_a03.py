# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def platform():
    """The whole platform: its base and the parts on it, in the world, in millimetres."""
    top_panel_placed = s3d.at(top_panel(), z=101)
    end_rail_placed = s3d.at(end_rail(), y=-580, z=1)
    middle_rail_placed = s3d.at(middle_rail(), y=-1, z=1)
    opposite_end_rail_placed = s3d.at(opposite_end_rail(), y=580, z=1)
    return s3d.assembly("platform", top_panel_placed, end_rail_placed, middle_rail_placed, opposite_end_rail_placed)


def top_panel(w=1000, d=1200, h=20):
    """A flat rectangular panel with uninterrupted faces and crisp square corners, spanning X and Y."""
    return s3d.group("top_panel_group", s3d.box("top_panel", w, d, h))


def end_rail(w=1000, d=40, h=101):
    """A rectangular rail running along X beneath the negative-Y edge, with its ends flush with the panel."""
    return s3d.group("end_rail_group", s3d.box("end_rail", w, d, h))


def middle_rail(w=1000, d=40, h=101):
    """A rectangular rail running along X midway between the outer rails."""
    return s3d.group("middle_rail_group", s3d.box("middle_rail", w, d, h))


def opposite_end_rail(w=1000, d=40, h=101):
    """A rectangular rail running along X beneath the positive-Y edge, forming a continuous deep outer face."""
    return s3d.group("opposite_end_rail_group", s3d.box("opposite_end_rail", w, d, h))
