# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(box_body(), x=0, y=0, z=0)
    return s3d.assembly("enclosure", body)


def box_body(w=260, d=561, h=112, ridge_x=5, ridge_w=33, ridge_h=1.5, groove_w=3, groove_depth=0.7, edge_r=1):
    outline = s3d.poly(pts=[(-w/2, 0), (w/2, 0), (w/2, h-3), (ridge_x+ridge_w/2, h-1), (ridge_x+groove_w/2, h+ridge_h), (ridge_x+groove_w/2, h+ridge_h-groove_depth), (ridge_x-groove_w/2, h+ridge_h-groove_depth), (ridge_x-groove_w/2, h+ridge_h), (ridge_x-ridge_w/2, h), (-w/2, h)])
    body = s3d.extrude("enclosure_skin", outline, h=d)
    body = s3d.at(body, rx=90, y=d/2)
    s3d.material(body, kind="plastic", color="#929292", roughness=0.65)
    return s3d.group("box_body", body)
