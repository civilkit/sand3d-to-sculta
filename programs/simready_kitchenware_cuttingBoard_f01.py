# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cuttingBoard_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cuttingBoard_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cuttingBoard_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab():
    placed = s3d.at(rounded_slab(), z=0.8)
    return s3d.assembly("slab", placed)


def rounded_slab(w=23, d=250, h=400, corner_r=66, edge_r=3):
    panel = s3d.extrude("panel", s3d.rect(w=d, d=h, r=corner_r), h=w)
    panel = s3d.fillet(panel, r=edge_r, edges="top bottom")
    panel = s3d.at(panel, rx=90, rz=90, x=-w / 2, z=h / 2)
    s3d.material(panel, kind="plastic", color="#e6e6e6", roughness=0.55)
    return s3d.group("rounded_slab", panel)
