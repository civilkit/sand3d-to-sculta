# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    """The whole enclosure: its base and the parts on it, in the world, in millimetres."""
    body_placed = s3d.at(body(), x=-0.4, y=-0.7)
    top_cap_placed = s3d.at(top_cap(), x=-0.4, y=-0.7, z=106.8)
    return s3d.assembly("enclosure", body_placed, top_cap_placed)


def body(w=261.3, d=562.1, h=107.6):
    """A long, low rectangular solid with straight vertical sides and square ends, its length along Y. Very slight edge rounding softens the otherwise boxy outline."""
    return s3d.group("body_group", s3d.box("body", w, d, h))


def top_cap(w=261.3, d=562.1, h=6.9):
    """A thin flat cap matching the body's outline, with a subtle seam beneath its perimeter. A narrow shallow recessed band runs along Y, slightly off centre across X."""
    return s3d.group("top_cap_group", s3d.box("top_cap", w, d, h))
