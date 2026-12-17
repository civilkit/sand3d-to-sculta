# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_white_b10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_white_b10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_white_b10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rectangular_case():
    body = s3d.at(case_body(), x=0, y=0, z=0)
    return s3d.assembly("rectangular_case", body)


def case_body(w=260, d=561, h=112, edge=2, ridge_x=6, ridge_w=30, rise=1.5, channel=0.7):
    profile = s3d.poly([(-w / 2 + edge, 0), (w / 2 - edge, 0), (w / 2, edge), (w / 2, h - edge * 2), (w / 2 - edge / 2, h - edge * 1.5), (ridge_x + ridge_w / 2, h - edge / 2), (ridge_x, h + rise), (ridge_x - ridge_w / 2, h), (ridge_x - ridge_w / 2 - edge, h - channel), (ridge_x - ridge_w / 2 - edge * 2, h), (-w / 2 + edge, h), (-w / 2, h - edge), (-w / 2, edge)])
    body = s3d.extrude("case", profile, h=d)
    body = s3d.at(body, y=d / 2, rx=90)
    s3d.material(body, kind="plastic", color="#898987", roughness=0.8)
    return s3d.group("case_body", body)
