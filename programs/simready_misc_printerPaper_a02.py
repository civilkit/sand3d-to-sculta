# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_printerPaper_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_printerPaper_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_printerPaper_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    rectangular_slab_placed = s3d.at(rectangular_slab(), y=-0.2, z=0.2)
    return s3d.assembly("slab", rectangular_slab_placed)


def rectangular_slab(w=303, d=212.2, h=62.1):
    """A single solid rectangular slab, long along X and wide along Y, with uniform thickness along Z. Its top and bottom are flat, its sides vertical, and its corners square; all faces are plain grey."""
    return s3d.group("rectangular_slab_group", s3d.box("rectangular_slab", w, d, h))
