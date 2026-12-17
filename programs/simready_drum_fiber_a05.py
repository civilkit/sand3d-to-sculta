# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-drum_fiber_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "drum_fiber_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/drum_fiber_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    body = s3d.at(can_body(), z=5)
    return s3d.assembly("can", body)


def can_body(d=396, h=457):
    body = s3d.cylinder("body", d=d, h=h)
    s3d.material(body, "steel", color="#969a9d")
    bottom = s3d.at(bottom_rim(), z=-5)
    lid = s3d.at(top_lid(), z=456)
    return s3d.group("can_body", body, bottom, lid)


def bottom_rim(r=204, h=20, inner_r=192, shoulder_r=198, foot_r=196, t=5):
    rim = s3d.revolve("rolled_base", s3d.poly([(0,t), (inner_r,t), (foot_r,0), (r-1,0), (r,2), (r,11), (shoulder_r+2,14), (shoulder_r,h), (0,h)]))
    s3d.material(rim, "steel", color="#969a9d")
    return s3d.group("bottom_rim", rim)


def top_lid(r=205, h=34, skirt_r=201, neck_r=200, skirt_h=13, lip_h=16, lip_t=1, rim_r=199, shoulder_r=196, shoulder_h=26, slope_r=189, slope_h=23, groove_outer=184, groove_inner=182, groove_h=17, bead_outer=177, bead_slope_h=29, bead_r=175, bead_h=32, recess_outer=171, recess_inner=164, recess_h=28, disc_r=161):
    profile = s3d.poly([(0,0), (skirt_r,0), (neck_r,skirt_h), (r,lip_h), (r-lip_t,h), (rim_r,h), (shoulder_r,shoulder_h), (slope_r,slope_h), (groove_outer,groove_h), (groove_inner,groove_h), (bead_outer,bead_slope_h), (bead_r,bead_h), (recess_outer,recess_h), (recess_inner,recess_h), (disc_r,bead_h), (0,bead_h)])
    lid = s3d.revolve("stepped_lid", profile)
    s3d.material(lid, "steel", color="#969a9d")
    return s3d.group("top_lid", lid)
