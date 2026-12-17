# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_boards_wooden_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_boards_wooden_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_boards_wooden_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    rectangular_slab_placed = s3d.at(rectangular_slab(), x=96.7, y=16.5, z=-54.5)
    return s3d.assembly("slab", rectangular_slab_placed)


def rectangular_slab(w=576.5, d=232.7, h=20.6):
    """A single solid rectangular slab with broad flat faces, straight parallel sides, square ends, and nearly sharp corners. Its long dimension runs along X and its uniform shallow thickness along Z."""
    return s3d.group("rectangular_slab_group", s3d.box("rectangular_slab", w, d, h))
