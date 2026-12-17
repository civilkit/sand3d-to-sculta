# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cup_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cup_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cup_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cup():
    part = s3d.at(tapered_cup(), x=0, y=0, z=0)
    return s3d.assembly("cup", part)


def tapered_cup(base_r=23, body_r=25, mouth_r=40, lip_r=42.395, h=104.8, base_h=5, floor_h=7, shoulder_h=101, inner_top_h=102, wall=2):
    profile = s3d.poly([(0, 0), (base_r, 0), (base_r, base_h), (body_r, base_h), (mouth_r, shoulder_h), (lip_r, h-wall), (lip_r, h), (mouth_r-wall/2, h-wall), (mouth_r-wall, inner_top_h), (base_r, floor_h+wall/2), (base_r-wall/2, floor_h), (0, floor_h)])
    body = s3d.revolve("cup_wall", profile)
    s3d.material(body, kind="plastic", color="#d9d9d5", roughness=0.45)
    return s3d.group("tapered_cup", body)
