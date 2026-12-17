# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_4m_closed_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_4m_closed_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_4m_closed_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def edge_strip():
    """The whole edge_strip: its base and the parts on it, in the world, in millimetres."""
    strip_placed = s3d.at(strip(), x=2.2, y=4.9)
    return s3d.assembly("edge_strip", strip_placed)


def strip(w=64.3, d=4002, h=453.3):
    """A long straight metal strip running along Y, with a broad flat vertical face and square-cut ends. Its continuous cross-section includes a narrow stepped raised top lip, a lengthwise recess just beneath it, and a slightly widened bottom edge."""
    return s3d.group("strip_group", s3d.box("strip", w, d, h))
