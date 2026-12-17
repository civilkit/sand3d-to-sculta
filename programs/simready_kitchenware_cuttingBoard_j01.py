# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cuttingBoard_j01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cuttingBoard_j01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cuttingBoard_j01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    body = s3d.at(panel_body(), x=-1.158, y=0.04553)
    return s3d.assembly("panel", body)


def panel_body(w=7.215, d=200.1, h=279.9, corner=20, edge=1.2, border=11, groove=3, groove_depth=2.4):
    body = s3d.extrude("slab", s3d.rect(w=h, d=d, r=corner), h=w)
    body = s3d.fillet(body, r=edge, edges="top bottom")
    body = s3d.at(body, x=-w / 2, z=h / 2, ry=90)
    outer = s3d.extrude("channel", s3d.rect(w=h-2*border, d=d-2*border, r=corner-border), h=groove_depth+edge)
    inner = s3d.extrude("channel_core", s3d.rect(w=h-2*(border+groove), d=d-2*(border+groove), r=corner-border-groove), h=groove_depth+3*edge)
    inner = s3d.at(inner, z=-edge)
    tool = s3d.cut(outer, inner)
    tool = s3d.at(tool, x=w/2-groove_depth, z=h/2, ry=90)
    body = s3d.cut(body, tool)
    s3d.material(body, kind="plastic", color="#858585", roughness=0.65)
    return s3d.group("panel_body", body)
