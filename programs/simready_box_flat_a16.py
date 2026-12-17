# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a16).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a16" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a16, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    """The whole slab: its base and the parts on it, in the world, in millimetres."""
    slab_body_placed = s3d.at(slab_body(), x=-2.4, y=1.2)
    return s3d.assembly("slab", slab_body_placed)


def slab_body(w=509.4, d=610.5, h=165.3):
    """A broad rectangular block with straight vertical sides, nearly square corners, and a flat, continuous top. A narrow shallow channel runs along Y across the full top near x = 6 mm; the top sections remain flush."""
    return s3d.group("slab_body_group", s3d.box("slab_body", w, d, h))
