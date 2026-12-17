# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a14).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a14" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a14, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    panel_slab_placed = s3d.at(panel_slab(), x=-0.9, y=-0.3)
    return s3d.assembly("slab", panel_slab_placed)


def panel_slab(w=437.3, d=602, h=84.4):
    """A broad rectangular slab with straight vertical sides and square corners, its long dimension along Y. Two flush top panels are defined by a narrow, shallow, crisp channel along Y, reaching both ends near the middle of the width."""
    return s3d.group("panel_slab_group", s3d.box("panel_slab", w, d, h))
