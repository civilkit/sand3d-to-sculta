# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_jar_pink_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_jar_pink_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_jar_pink_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(can_body(), z=0.38)
    cap = s3d.at(lid(), z=64.5)
    return s3d.assembly("canister", body, cap)


def can_body(d=94, h=65.5, foot_d=88, shoulder_d=92, foot_h=3, shoulder_z=57, neck_z=62, lip=1):
    r = d / 2
    body = s3d.revolve("body", s3d.poly([(0, 0), (foot_d / 2, 0), (r-lip, lip), (r, foot_h), (r, shoulder_z-12), (shoulder_d/2, shoulder_z), (r, neck_z), (r, h), (0, h)]))
    s3d.material(body, "painted_metal", color="#777c72", roughness=0.45)
    return s3d.group("can_body", body)


def lid(d=96.94, h=12.74, edge=0.8, groove_r=35.5, groove_w=4, groove_depth=0.9, skirt_h=2):
    r = d/2
    cap = s3d.revolve("lid", s3d.poly([(0, 0), (r-edge, 0), (r-edge, skirt_h), (r, skirt_h+edge), (r, h-edge), (r-edge, h), (groove_r+groove_w, h), (groove_r, h-groove_depth), (groove_r-groove_w, h), (0, h)]))
    s3d.material(cap, "painted_metal", color="#85897e", roughness=0.4)
    return s3d.group("lid", cap)
