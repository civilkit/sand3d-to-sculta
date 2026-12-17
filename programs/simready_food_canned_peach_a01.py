# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_peach_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_peach_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_peach_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tin_can():
    wall = s3d.at(can_wall(), z=0.75)
    top = s3d.at(top_lid(), z=98.5)
    bottom = s3d.at(bottom_lid(), z=0)
    return s3d.assembly("tin_can", wall, top, bottom)


def can_wall(d=75, h=100, rib_depth=0.28, pitch=4.4, rib_start=5, rib_count=19):
    r = d / 2
    pts = [(0, 0), (r, 0)]
    for i in range(rib_count):
        z = rib_start + i * pitch
        pts.extend([(r, z), (r-rib_depth, z+pitch/4), (r-rib_depth, z+pitch/2), (r, z+pitch*3/4)])
    pts.extend([(r, h), (0, h)])
    wall = s3d.revolve("ribbed_wall", s3d.poly(pts))
    s3d.material(wall, "steel", color="#989b9c", roughness=0.45)
    return s3d.group("can_wall", wall)


def top_lid(d=75.85, h=3, flat=2.1, groove=0.5, ring_pitch=4.5, centre_d=43, rim_w=1):
    r = d/2
    pts = [(0, 0), (r-rim_w, 0), (r, h-groove), (r-rim_w/2, h), (r-rim_w, flat)]
    for i in range(3):
        radius = centre_d/2 + (2-i)*ring_pitch
        pts.extend([(radius+rim_w, flat), (radius, flat-groove), (radius-rim_w, flat)])
    pts.append((0, flat))
    lid = s3d.revolve("stamped_top", s3d.poly(pts))
    s3d.material(lid, "steel", color="#989b9c", roughness=0.45)
    return s3d.group("top_lid", lid)


def bottom_lid(d=75.85, h=3, flat=0.95, groove=0.45, ring_pitch=4.5, centre_d=41, rim_w=1):
    r = d/2
    pts = [(0, h), (r-rim_w, h), (r, groove), (r-rim_w/2, 0), (r-rim_w, flat)]
    for i in range(3):
        radius = centre_d/2 + (2-i)*ring_pitch
        pts.extend([(radius+rim_w, flat), (radius, flat+groove), (radius-rim_w, flat)])
    pts.append((0, flat))
    lid = s3d.revolve("stamped_bottom", s3d.poly(pts))
    s3d.material(lid, "steel", color="#989b9c", roughness=0.45)
    return s3d.group("bottom_lid", lid)
