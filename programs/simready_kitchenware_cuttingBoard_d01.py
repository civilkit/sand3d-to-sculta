# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cuttingBoard_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cuttingBoard_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cuttingBoard_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    """The whole panel: its base and the parts on it, in the world, in millimetres."""
    framed_panel_placed = framed_panel()
    return s3d.assembly("panel", framed_panel_placed)


def framed_panel(w=9.7, d=269.6, h=409.3):
    """A thin rectangular panel spanning Y and Z, with its flat unbroken back facing -X. The +X front has a broad flat center surrounded by a shallow narrow groove with beveled inner edges and a slim continuous outer border; all four outer corners remain square."""
    return s3d.group("framed_panel_group", s3d.box("framed_panel", w, d, h))
