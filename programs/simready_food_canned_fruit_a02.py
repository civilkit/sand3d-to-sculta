# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_fruit_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_fruit_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_fruit_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    body = s3d.at(can_body(), x=0.5459, y=0.4488, z=0.01)
    return s3d.assembly("can", body)


def can_body(d=75.2, h=101.5, rim_d=75.85, rim_h=1, rib_pitch=4.7, rib_count=18, rib_start=7, rib_depth=0.25):
    profile = [(0, 0), (rim_d / 2, 0), (rim_d / 2, rim_h), (d / 2, rim_h)]
    for i in range(rib_count):
        z = rib_start + i * rib_pitch
        profile.extend([(d / 2, z), (d / 2 + rib_depth, z + rib_pitch / 4), (d / 2, z + rib_pitch / 2)])
    profile.extend([(d / 2, h - rim_h), (0, h - rim_h)])
    wall = s3d.revolve("ribbed_body", s3d.poly(profile))
    s3d.material(wall, "steel", color="#969995", roughness=0.38)
    lid = s3d.at(top_lid(), x=0, y=0, z=h-2)
    return s3d.group("can_body", wall, lid)


def top_lid(d=75.85, h=2, inset=0.8, groove_depth=0.45, ring_pitch=4.5, centre_r=22):
    pts = [(0, 0), (d / 2, 0), (d / 2, h), (d / 2 - inset, h), (d / 2 - inset, h - groove_depth)]
    for i in range(3):
        r = centre_r + (2-i) * ring_pitch
        pts.extend([(r + inset, h - groove_depth), (r, h - 2 * groove_depth), (r - inset, h - groove_depth)])
    pts.extend([(0, h - groove_depth)])
    lid = s3d.revolve("pressed_lid", s3d.poly(pts))
    s3d.material(lid, "steel", color="#969995", roughness=0.38)
    return s3d.group("top_lid", lid)