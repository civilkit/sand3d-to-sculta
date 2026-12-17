# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cup_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cup_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cup_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cup():
    body = s3d.at(tapered_cup(), x=-0.4282, y=-0.2081, z=0)
    return s3d.assembly("cup", body)


def tapered_cup(h=109.8, wall=1, base_r=24, foot_z=5, lower_z=29, collar_z=81, flare_z=94, lip_z=107, lip_r=40):
    outer = [(base_r, 0), (base_r + wall, wall), (base_r + wall, foot_z), (25.8, 7), (27.8, lower_z), (28.3, lower_z + wall), (32.8, collar_z), (33.5, collar_z + wall), (34.8, flare_z), (38.8, 105), (lip_r, lip_z), (lip_r, h - wall), (lip_r - wall, h)]
    inner = [(r - wall, z) for r, z in reversed(outer[2:])]
    profile = [(0, 0)] + outer + inner + [(base_r - wall, wall), (0, wall)]
    body = s3d.revolve("cup_wall", s3d.poly(profile))
    s3d.material(body, "plastic", color="#9d9d9d", roughness=0.38)
    return s3d.group("tapered_cup", body)
