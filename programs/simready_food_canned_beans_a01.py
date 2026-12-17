# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_beans_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_beans_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_beans_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    body = s3d.at(can_body(), x=0.55, y=0.31, z=0)
    return s3d.assembly("can", body)


def can_body(d=75, h=102.1, rim_d=76, lip=1, inset=3):
    r = d / 2
    rr = rim_d / 2
    outline = [(0, inset), (r-lip, inset), (r-lip, lip), (r, 0), (rr, lip), (r, inset), (r, h-inset), (rr, h-lip), (r, h), (r-lip, h-lip), (r-lip, h-inset), (0, h-inset)]
    body = s3d.revolve("smooth_wall_and_rims", s3d.poly(outline))
    s3d.material(body, "steel", color="#a5a8aa", roughness=0.35)
    top = s3d.at(top_lid(), z=98.1)
    bottom = s3d.at(bottom_lid(), z=1)
    return s3d.group("can_body", body, top, bottom)


def top_lid(d=73.6, h=3, center_r=20, pitch=5.5, relief=0.8, base=1):
    r = d / 2
    profile = [(0, 0), (r, 0), (r, base), (center_r+pitch*3, base), (center_r+pitch*2.5, base+relief), (center_r+pitch*2, base), (center_r+pitch*1.5, base+relief), (center_r+pitch, base), (center_r+pitch*0.5, base+relief), (center_r, base), (0, base)]
    lid = s3d.revolve("stamped_top", s3d.poly(profile))
    s3d.material(lid, "steel", color="#b1b4b6", roughness=0.3)
    return s3d.group("top_lid", lid)


def bottom_lid(d=73.6, h=2, recess=1.7):
    lid = s3d.at(s3d.cylinder("bottom_closure", d=d, h=h), z=recess)
    s3d.material(lid, "steel", color="#a5a8aa", roughness=0.35)
    return s3d.group("bottom_lid", lid)
