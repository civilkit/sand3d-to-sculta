# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b14).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b14" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b14, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    slab_body_placed = s3d.at(slab_body(), x=0.2, y=1.3, z=0.4)
    return s3d.assembly("slab", slab_body_placed)


def slab_body(w=436.6, d=602, h=84.5):
    """A broad rectangular slab with straight vertical sides and crisp square corners, its long dimension along Y. A narrow shallow channel runs the full length of the otherwise flat top near X = 0, dividing it into two nearly equal broad strips without separating the body."""
    return s3d.group("slab_body_group", s3d.box("slab_body", w, d, h))
