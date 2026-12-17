# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-hvac_vent_system_mount_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "hvac_vent_system_mount_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/hvac_vent_system_mount_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def tower_frame():
    band = s3d.at(rail_band(), z=520)
    posts = s3d.at(corner_posts(), x=337, z=18)
    posts_image = s3d.transform(s3d.copy(posts), mirror="x")
    base = s3d.at(braced_base(), x=287.5)
    base_image = s3d.transform(s3d.copy(base), mirror="x")
    return s3d.assembly("tower_frame", band, posts, posts_image, base, base_image)


def rail_band(w=660, d=736, h=250, t=5):
    rail = s3d.extrude("band", s3d.rect(w=w, d=d), h=h)
    tool = s3d.at(s3d.box("opening", w=w-2*t, d=d-2*t, h=h+2*t), z=-t)
    rail = s3d.cut(rail, tool)
    s3d.material(rail, "galvanized_steel" if False else "steel", color="#888b8c")
    return s3d.group("rail_band", rail)


def corner_posts(w=50, depth=48, span=691, h=3977, r=8):
    post = s3d.extrude("upright", s3d.rect(w=w, d=depth, r=r), h=h)
    s3d.material(post, "steel", color="#888b8c")
    a = s3d.at(post, y=-span/2)
    b = s3d.at(s3d.copy(a), y=span/2)
    return s3d.group("corner_posts", a, b)


def braced_base(offset=49.5, foot_w=108, foot_d=797.8, t=19, post_span=691, brace_w=50, brace_d=40, rise=410, run=192, start=145, tie_h=41, tie_z=190, tab_w=155, tab_d=157, tab_y=250):
    sole = s3d.at(s3d.box("sole", w=foot_w, d=foot_d, h=t), x=offset)
    tab = s3d.at(s3d.box("anchor_tab", w=tab_w, d=tab_d, h=t), x=offset-(tab_w-foot_w)/2, y=tab_y)
    tab2 = s3d.at(s3d.copy(tab), y=-tab_y)
    length = math.sqrt(rise*rise+run*run)
    brace = s3d.at(s3d.box("diagonal", w=brace_w, d=brace_d, h=length), x=offset, y=start, z=t, rx=-math.degrees(math.atan2(run,rise)))
    brace2 = s3d.transform(s3d.copy(brace), mirror="y")
    tie = s3d.at(s3d.box("tie", w=brace_w, d=2*(start+run*(tie_z-t)/rise), h=tie_h), x=offset, z=tie_z)
    frame = s3d.join(sole, tab, tab2, brace, brace2, tie)
    s3d.material(frame, "steel", color="#888b8c")
    return s3d.group("braced_base", frame)
