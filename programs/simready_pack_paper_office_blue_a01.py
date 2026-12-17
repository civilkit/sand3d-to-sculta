# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pack_paper_office_blue_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pack_paper_office_blue_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pack_paper_office_blue_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    rectangular_block_placed = rectangular_block()
    return s3d.assembly("block", rectangular_block_placed)


def rectangular_block(w=212.2, d=303, h=62.1):
    """A single solid rectangular slab with a broad flat top, straight vertical sides, square corners, and uniform thickness. Its longer horizontal dimension runs along Y."""
    return s3d.group("rectangular_block_group", s3d.box("rectangular_block", w, d, h))
