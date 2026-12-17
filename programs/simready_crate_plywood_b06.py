# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-crate_plywood_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "crate_plywood_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/crate_plywood_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel_crate():
    """The whole panel_crate: its base and the parts on it, in the world, in millimetres."""
    framed_box_placed = s3d.at(framed_box(), z=41)
    panelled_top_placed = s3d.at(panelled_top(), z=979)
    bottom_runner_placed = s3d.at(bottom_runner(), x=1433)
    bottom_runner_image = s3d.transform(s3d.copy(bottom_runner_placed), mirror="x")
    intermediate_runner_placed = s3d.at(intermediate_runner(), x=500)
    intermediate_runner_image = s3d.transform(s3d.copy(intermediate_runner_placed), mirror="x")
    return s3d.assembly("panel_crate", framed_box_placed, panelled_top_placed, bottom_runner_placed, bottom_runner_image, intermediate_runner_placed, intermediate_runner_image)


def framed_box(w=3001, d=2010, h=978):
    """Broad rectangular enclosure with square corners and straight vertical walls. Narrow perimeter rails and proud upright dividers surround three shallow inset panels on each long side and two on each end."""
    return s3d.group("framed_box_group", s3d.box("framed_box", w, d, h))


def panelled_top(w=3001, d=2010, h=40):
    """Flat lid divided into three panels along X and two along Y, with shallow recessed faces inside narrow perimeter and crossing rails."""
    return s3d.group("panelled_top_group", s3d.box("panelled_top", w, d, h))


def bottom_runner(w=132, d=2003, h=56):
    """Low rectangular runner extending along Y beneath a side upright, forming small downward projections at both long sides."""
    return s3d.group("bottom_runner_group", s3d.box("bottom_runner", w, d, h))


def intermediate_runner(w=132, d=2003, h=56):
    """Low rectangular runner extending along Y beneath an intermediate pair of side uprights."""
    return s3d.group("intermediate_runner_group", s3d.box("intermediate_runner", w, d, h))
