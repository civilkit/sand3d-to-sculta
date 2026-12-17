# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_b20).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_b20" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_b20, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = s3d.at(box_body(), x=0.3)
    return s3d.assembly("carton", box_body_placed)


def box_body(w=299.7, d=621.6, h=302.2):
    """A plain elongated rectangular carton, with its long dimension along Y and nearly square ends perpendicular to Y. All six faces are flat, with crisp corners and flush edges, without projecting lids, rims, or surface markings."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))
