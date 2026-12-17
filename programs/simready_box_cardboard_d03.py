# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_d03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_d03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_d03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(box_body(), x=0, y=0, z=0)
    end = s3d.at(edge_return(), x=168.7, y=0, z=0)
    twin = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.assembly("enclosure", body, end, twin)


def box_body(w=334, d=264.4, h=161, bottom_r=6, top_r=1):
    body = s3d.box("body", w=w, d=d, h=h)
    s3d.fillet(body, r=bottom_r, edges="bottom")
    s3d.fillet(body, r=top_r, edges="top")
    s3d.material(body, kind="painted_metal", color="#898b8c", roughness=0.65)
    return s3d.group("box_body", body)


def edge_return(w=7.4, d=256, h=166.1, wall_h=155.5, lip_w=5.4, lip_d=246, bevel=1):
    panel = s3d.box("end_panel", w=w, d=d, h=wall_h)
    s3d.fillet(panel, r=bevel, edges="all")
    lip = s3d.box("folded_lip", w=lip_w, d=lip_d, h=h-wall_h+bevel)
    s3d.fillet(lip, r=bevel, edges="all")
    lip = s3d.at(lip, x=(w-lip_w)/2, z=wall_h-bevel)
    s3d.join(panel, lip)
    s3d.material(panel, kind="painted_metal", color="#898b8c", roughness=0.65)
    return s3d.group("edge_return", panel)
