# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_2m_open_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_2m_open_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_2m_open_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def blind():
    """The whole blind: its base and the parts on it, in the world, in millimetres."""
    head_rail_placed = s3d.at(head_rail(), x=2.2, y=-0.4, z=2509)
    slat_stack_placed = s3d.at(slat_stack(), x=2, z=113.5)
    bottom_rail_placed = bottom_rail()
    ladder_run_placed = s3d.at(ladder_run(), x=2, y=-0.5, z=88)
    return s3d.assembly("blind", head_rail_placed, slat_stack_placed, bottom_rail_placed, ladder_run_placed)


def head_rail(w=59.5, d=1889, h=60):
    """Thick rectangular head rail spanning along Y, with subtly rounded edges."""
    return s3d.group("head_rail_group", s3d.box("head_rail", w, d, h))


def slat_stack(w=47, d=1883, h=2374):
    """Seventy-five evenly spaced horizontal slats span along Y. Each has a shallow tilt across X, thin edges, and aligned ends, forming a finely toothed silhouette."""
    return s3d.group("slat_stack_group", s3d.box("slat_stack", w, d, h))


def bottom_rail(w=49, d=1883, h=89):
    """Thick bottom rail spans along Y beneath the slats, with softly rounded edges."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def ladder_run(w=52, d=1093, h=2422):
    """Two narrow vertical ladder tapes at Y = -536 and Y = 535 extend between the rails. Each has front and back strips across the slat thickness with slender connecting rungs."""
    return s3d.group("ladder_run_group", s3d.box("ladder_run", w, d, h))
