# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_a12).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_a12" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_a12, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def chest():
    """The whole chest: its base and the parts on it, in the world, in millimetres."""
    lower_body_placed = s3d.at(lower_body(), x=-8.4, y=0.2)
    upper_bands_placed = s3d.at(upper_bands(), x=-8.4, y=0.2, z=174)
    return s3d.assembly("chest", lower_body_placed, upper_bands_placed)


def lower_body(w=355, d=507, h=176):
    """A plain rectangular chest body with vertical walls, sharp corners, and a flat bottom without feet."""
    return s3d.group("lower_body_group", s3d.box("lower_body", w, d, h))


def upper_bands(w=355, d=507, h=180):
    """Three shallow rectangular bands stacked along Z, sharing the body's outer outline. Narrow recessed horizontal seams run around all four sides between the bands and above the lower body; the uppermost band has a broad flat top."""
    return s3d.group("upper_bands_group", s3d.box("upper_bands", w, d, h))
