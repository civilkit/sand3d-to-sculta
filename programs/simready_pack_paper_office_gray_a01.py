# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pack_paper_office_gray_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pack_paper_office_gray_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pack_paper_office_gray_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    slab_body_placed = slab_body()
    return s3d.assembly("slab", slab_body_placed)


def slab_body(w=212.2, d=303, h=62.1):
    """A single broad rectangular solid with a flat top, plain vertical sides, and square corners. Its longer dimension runs along Y, with uniform thickness along Z."""
    return s3d.group("slab_body_group", s3d.box("slab_body", w, d, h))
