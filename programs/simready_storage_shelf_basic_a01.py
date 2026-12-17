# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-storage_shelf_basic_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "storage_shelf_basic_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/storage_shelf_basic_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def shelving():
    """The whole shelving: its base and the parts on it, in the world, in millimetres."""
    bottom_shelf_placed = s3d.at(bottom_shelf(), z=13)
    end_post_placed = s3d.at(end_post(), x=612, y=-1225.5, z=2.5)
    end_post_image = s3d.transform(s3d.copy(end_post_placed), mirror="x")
    far_post_placed = s3d.at(far_post(), x=612, y=1225.5, z=2.5)
    far_post_image = s3d.transform(s3d.copy(far_post_placed), mirror="x")
    lower_shelf_placed = s3d.at(lower_shelf(), z=615)
    middle_shelf_placed = s3d.at(middle_shelf(), z=1164)
    upper_shelf_placed = s3d.at(upper_shelf(), z=1750)
    top_shelf_placed = s3d.at(top_shelf(), z=2300)
    return s3d.assembly("shelving", bottom_shelf_placed, end_post_placed, end_post_image, far_post_placed, far_post_image, lower_shelf_placed, middle_shelf_placed, upper_shelf_placed, top_shelf_placed)


def bottom_shelf(w=1254, d=2484, h=46):
    """Broad thin rectangular shelf spanning X and Y."""
    return s3d.group("bottom_shelf_group", s3d.box("bottom_shelf", w, d, h))


def end_post(w=43, d=43, h=2423):
    """Slender straight corner upright extending slightly above the upper shelf."""
    return s3d.group("end_post_group", s3d.box("end_post", w, d, h))


def far_post(w=43, d=43, h=2423):
    """Slender straight corner upright at the opposite Y end, extending slightly above the upper shelf."""
    return s3d.group("far_post_group", s3d.box("far_post", w, d, h))


def lower_shelf(w=1254, d=2484, h=46):
    """Thin rectangular shelf with the same footprint as the bottom shelf."""
    return s3d.group("lower_shelf_group", s3d.box("lower_shelf", w, d, h))


def middle_shelf(w=1254, d=2484, h=46):
    """Thin rectangular shelf spanning the open frame."""
    return s3d.group("middle_shelf_group", s3d.box("middle_shelf", w, d, h))


def upper_shelf(w=1254, d=2484, h=46):
    """Thin rectangular shelf with open space above and below."""
    return s3d.group("upper_shelf_group", s3d.box("upper_shelf", w, d, h))


def top_shelf(w=1254, d=2484, h=46):
    """Thin rectangular top shelf sitting just below the tips of the four posts."""
    return s3d.group("top_shelf_group", s3d.box("top_shelf", w, d, h))
