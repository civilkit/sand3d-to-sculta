# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a13).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a13" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a13, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    """The whole enclosure: its base and the parts on it, in the world, in millimetres."""
    enclosure_body_placed = s3d.at(enclosure_body(), x=1.5, y=0.9)
    return s3d.assembly("enclosure", enclosure_body_placed)


def enclosure_body(w=361.8, d=609.6, h=165.4):
    """A low rectangular enclosure elongated along Y, with straight vertical walls, nearly square corners, and a broad flush top. A narrow shallow channel follows Y near the top's centre and terminates in a small notch at the short end."""
    return s3d.group("enclosure_body_group", s3d.box("enclosure_body", w, d, h))
