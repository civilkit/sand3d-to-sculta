# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pack_paper_office_mint_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pack_paper_office_mint_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pack_paper_office_mint_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    rectangular_slab_placed = rectangular_slab()
    return s3d.assembly("slab", rectangular_slab_placed)


def rectangular_slab(w=212.2, d=303, h=62.1):
    """A solid rectangular slab with a broad flat top, straight vertical sides, and sharp corners. Its longer dimension runs along Y, with uniform thickness along Z and no seams or grooves."""
    return s3d.group("rectangular_slab_group", s3d.box("rectangular_slab", w, d, h))
