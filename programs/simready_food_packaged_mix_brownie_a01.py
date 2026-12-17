# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_packaged_mix_brownie_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_packaged_mix_brownie_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_packaged_mix_brownie_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    """The whole block: its base and the parts on it, in the world, in millimetres."""
    body_placed = s3d.at(body(), x=0.1, y=0.1, z=0.4)
    return s3d.assembly("block", body_placed)


def body(w=99, d=195.8, h=282.2):
    """A single solid upright rectangular block with flat faces and sharp straight edges. Its narrow dimension follows X, its wider dimension follows Y, and its height follows Z; the top is level with no grooves or projections."""
    return s3d.group("body_group", s3d.box("body", w, d, h))
