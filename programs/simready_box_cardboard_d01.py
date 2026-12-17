# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(box_body(), x=0, y=0, z=0)
    panel = s3d.at(edge_panel(), x=168.8, y=0, z=3)
    image = s3d.transform(s3d.copy(panel), mirror="x")
    return s3d.assembly("enclosure", body, panel, image)


def box_body(w=332, d=264.4, h=161, r=1.5):
    body = s3d.box("case", w=w, d=d, h=h)
    body = s3d.fillet(body, r=r)
    s3d.material(body, kind="painted_metal", color="#b7b9b8", roughness=0.65)
    return s3d.group("box_body", body)


def edge_panel(w=7.2, d=256, h=163.1, r=2):
    panel = s3d.box("end_panel_and_lip", w=w, d=d, h=h)
    panel = s3d.fillet(panel, r=r)
    s3d.material(panel, kind="painted_metal", color="#b7b9b8", roughness=0.65)
    return s3d.group("edge_panel", panel)
