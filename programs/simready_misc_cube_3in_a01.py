# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_cube_3in_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_cube_3in_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_cube_3in_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    """The whole enclosure: its base and the parts on it, in the world, in millimetres."""
    cabinet_body_placed = cabinet_body()
    inset_panel_placed = s3d.at(inset_panel(), x=39.3, z=1)
    return s3d.assembly("enclosure", cabinet_body_placed, inset_panel_placed)


def cabinet_body(w=76.2, d=76.2, h=76.2):
    """Nearly cubic enclosure with flat square walls and sharp corners. Shallow offsets at the top and bottom leave narrow panel ledges."""
    return s3d.group("cabinet_body_group", s3d.box("cabinet_body", w, d, h))


def inset_panel(w=4.5, d=74.2, h=74.2):
    """Broad square panel on the positive X face, projecting slightly beyond the body. Its edges stop just short of the body's top, bottom, and upright edges, preserving a narrow reveal."""
    return s3d.group("inset_panel_group", s3d.box("inset_panel", w, d, h))
