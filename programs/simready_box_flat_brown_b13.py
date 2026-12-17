# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b13).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b13" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b13, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def grooved_block():
    """The whole grooved_block: its base and the parts on it, in the world, in millimetres."""
    block_placed = block()
    return s3d.assembly("grooved_block", block_placed)


def block(w=361.9, d=609.6, h=165.4):
    """A single low rectangular block elongated along Y, with straight vertical sides and square corners. A narrow shallow groove with sloping edges follows Y across the full top near X = 2, leaving broad flat areas on either side."""
    return s3d.group("block_group", s3d.box("block", w, d, h))
