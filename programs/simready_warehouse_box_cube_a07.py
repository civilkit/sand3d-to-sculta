# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-warehouse_box_cube_a07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "warehouse_box_cube_a07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/warehouse_box_cube_a07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    solid_block_placed = solid_block()
    return s3d.assembly("block", solid_block_placed)


def solid_block(w=514.3, d=507.7, h=522.3):
    """A plain, nearly cubic solid with flat rectangular faces aligned to the world axes, straight edges, and sharp corners. Its top and sides form an uninterrupted outer outline without markings or seams."""
    return s3d.group("solid_block_group", s3d.box("solid_block", w, d, h))
