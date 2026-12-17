# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_peach_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_peach_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_peach_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    body = s3d.at(ribbed_body(), x=0.77, y=0.2764, z=1.01)
    return s3d.assembly("can", body)


def ribbed_body(d=75, h=99.5, rib_depth=0.25, pitch=4.7, count=18, band=5):
    r = d / 2
    pts = [(0, 0), (r, 0), (r, band)]
    for i in range(count):
        z = band + i * pitch
        pts.extend([(r, z), (r-rib_depth, z+pitch/3), (r-rib_depth, z+pitch*2/3), (r, z+pitch)])
    pts.extend([(r, h), (0, h)])
    body = s3d.revolve("ribbed_wall", s3d.poly(pts))
    s3d.material(body, "steel", color="#999b9c", roughness=0.4)
    top = s3d.at(top_lid(), z=h-1)
    bottom = s3d.at(bottom_lid(), z=-1)
    return s3d.group("ribbed_body", body, top, bottom)


def top_lid(d=75.85, h=2, recess=0.7, center_r=21, spacing=4.5):
    r = d/2
    pts = [(0, 0), (r, 0), (r, h), (r-0.5, h), (r-1, h-recess), (r-2, h-recess)]
    for i in range(3):
        radius = center_r + (2-i)*spacing
        pts.extend([(radius+1, h-recess), (radius, h-recess*2), (radius-1, h-recess)])
    pts.extend([(0, h-recess)])
    lid = s3d.revolve("stamped_top", s3d.poly(pts))
    s3d.material(lid, "steel", color="#999b9c", roughness=0.4)
    return s3d.group("top_lid", lid)


def bottom_lid(d=75.85, h=2, recess=0.7, center_r=20.5, spacing=4.5):
    r = d/2
    pts = [(0, h), (r, h), (r, 0), (r-0.5, 0), (r-1, recess), (r-2, recess)]
    for i in range(3):
        radius = center_r + (2-i)*spacing
        pts.extend([(radius+1, recess), (radius, recess*2), (radius-1, recess)])
    pts.extend([(0, recess)])
    lid = s3d.revolve("stamped_bottom", s3d.poly(pts))
    s3d.material(lid, "steel", color="#999b9c", roughness=0.4)
    return s3d.group("bottom_lid", lid)