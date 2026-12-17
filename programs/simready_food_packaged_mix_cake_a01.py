# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_packaged_mix_cake_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_packaged_mix_cake_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_packaged_mix_cake_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    rectangular_block_placed = s3d.at(rectangular_block(), x=-0.1, z=0.7)
    return s3d.assembly("block", rectangular_block_placed)


def rectangular_block(w=125.7, d=313.9, h=412.6):
    """A solid upright rectangular block with broad flat faces, a flat top, and sharp square corners. Its narrow dimension follows X, its broad dimension follows Y, and its height follows Z."""
    return s3d.group("rectangular_block_group", s3d.box("rectangular_block", w, d, h))
