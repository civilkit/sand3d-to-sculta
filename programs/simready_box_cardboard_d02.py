# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_d02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_d02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_d02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(box_body(), x=0, y=0, z=0)
    panel = s3d.at(edge_panel(), x=168.7, y=0, z=0)
    image = s3d.transform(s3d.copy(panel), mirror="x")
    return s3d.assembly("enclosure", body, panel, image)


def box_body(w=332, d=264.4, h=161, radius=1.5):
    body = s3d.box("body", w=w, d=d, h=h)
    body = s3d.fillet(body, r=radius)
    s3d.material(body, kind="painted_metal", color="#858585")
    return s3d.group("box_body", body)


def edge_panel(w=7.4, d=256, h=166.1, radius=3, seam=2, lip_h=11):
    panel = s3d.box("folded_panel", w=w, d=d, h=h)
    panel = s3d.fillet(panel, r=radius)
    recess = s3d.at(s3d.box("top_seam", w=seam*2, d=d+seam*2, h=lip_h+seam), x=-w/2, z=h-lip_h)
    panel = s3d.cut(panel, recess)
    s3d.material(panel, kind="painted_metal", color="#858585")
    return s3d.group("edge_panel", panel)
