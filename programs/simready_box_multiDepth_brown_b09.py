# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_brown_b09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_brown_b09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_brown_b09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banded_box():
    """The whole banded_box: its base and the parts on it, in the world, in millimetres."""
    lower_body_placed = lower_body()
    band_stack_placed = s3d.at(band_stack(), z=176)
    return s3d.assembly("banded_box", lower_body_placed, band_stack_placed)


def lower_body(w=405, d=410, h=178):
    """A square, straight-sided lower box with lightly rounded vertical corners and a softened bottom edge."""
    return s3d.group("lower_body_group", s3d.box("lower_body", w, d, h))


def band_stack(w=405, d=410, h=232):
    """Four flush, shallow horizontal bands extend around all four sides, separated by narrow recessed joints. The stack has the same lightly softened corners as the lower body."""
    solid = s3d.box("band_stack", w, d, h)
    top_half_placed = s3d.at(top_half(), x=-101.5, z=229)
    top_half_image = s3d.transform(s3d.copy(top_half_placed), mirror="x")
    return s3d.group("band_stack_group", solid, top_half_placed, top_half_image)


def top_half(w=202, d=410, h=5):
    """A broad flat lid half with a thin outer lip, meeting its mirrored half along a straight joint parallel to Y. A short narrow downward notch marks the joint at the front and back edges."""
    return s3d.group("top_half_group", s3d.box("top_half", w, d, h))
