# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-crate_plywood_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "crate_plywood_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/crate_plywood_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    b = s3d.at(base(), z=0)
    e = s3d.at(end_wall(), x=248, z=68)
    twin = s3d.transform(s3d.copy(e), mirror="x")
    f = s3d.at(front_wall(), y=-480, z=68)
    r = s3d.at(back_wall(), y=480, z=68)
    t = s3d.at(lid(), z=957)
    return s3d.assembly("crate", b, e, twin, f, r, t)


def base(w=994, d=1000, h=108, runner=132, foot_h=55, deck_z=55, deck_t=25, rail=58):
    deck = s3d.at(s3d.box("deck", w=w, d=d, h=deck_t), z=deck_z)
    feet = s3d.at(s3d.box("runner", w=w, d=runner, h=foot_h+deck_t), on=s3d.grid(nx=1, ny=2, py=d-runner))
    rails = s3d.at(s3d.box("base_rail", w=rail, d=d, h=h-deck_z), on=s3d.grid(nx=2, px=w-rail), z=deck_z)
    mid = s3d.at(s3d.box("bottom_crossbar", w=w, d=rail, h=deck_t), z=deck_z-deck_t/3)
    s3d.join(deck, feet, rails, mid)
    s3d.material(deck, "pine", color="#96764e")
    return s3d.group("base", deck)


def end_wall(w=498, d=1000, h=910, recess=27, post=60, lower=38, upper=54):
    core = s3d.at(s3d.box("wall_core", w=w-recess, d=d-post, h=h), x=-recess/2)
    uprights = s3d.at(s3d.box("corner_posts", w=post, d=post, h=h), on=s3d.grid(nx=1, ny=2, py=d-post), x=(w-post)/2)
    middle = s3d.at(s3d.box("middle_post", w=post, d=post, h=h), x=(w-post)/2)
    low = s3d.at(s3d.box("lower_rail", w=post, d=d, h=lower), x=(w-post)/2)
    high = s3d.at(s3d.box("upper_rail", w=post, d=d, h=upper), x=(w-post)/2, z=h-upper)
    s3d.join(core, uprights, middle, low, high)
    s3d.material(core, "pine", color="#96764e")
    return s3d.group("end_wall", core)


def front_wall(w=994, d=36, h=910, post=86, middle=60, recess=27, lower=38, upper=54):
    panel = s3d.at(s3d.box("panels", w=w, d=d, h=h), y=recess)
    ends = s3d.at(s3d.box("edge_posts", w=post, d=d, h=h), on=s3d.grid(nx=2, px=w-post))
    mid = s3d.box("centre_post", w=middle, d=d, h=h)
    low = s3d.box("bottom_rail", w=w, d=d, h=lower)
    high = s3d.at(s3d.box("top_rail", w=w, d=d, h=upper), z=h-upper)
    s3d.join(panel, ends, mid, low, high)
    s3d.material(panel, "pine", color="#96764e")
    return s3d.group("front_wall", panel)


def back_wall(w=994, d=36, h=910, post=86, middle=60, recess=27, lower=38, upper=54):
    panel = s3d.at(s3d.box("panels", w=w, d=d, h=h), y=-recess)
    ends = s3d.at(s3d.box("edge_posts", w=post, d=d, h=h), on=s3d.grid(nx=2, px=w-post))
    mid = s3d.box("centre_post", w=middle, d=d, h=h)
    low = s3d.box("bottom_rail", w=w, d=d, h=lower)
    high = s3d.at(s3d.box("top_rail", w=w, d=d, h=upper), z=h-upper)
    s3d.join(panel, ends, mid, low, high)
    s3d.material(panel, "pine", color="#96764e")
    return s3d.group("back_wall", panel)


def lid(w=994, d=1004, h=55, panel_h=28, rail=58):
    panel = s3d.box("top_panels", w=w, d=d, h=panel_h)
    sides = s3d.at(s3d.box("top_edge", w=rail, d=d, h=h), on=s3d.grid(nx=2, px=w-rail))
    ends = s3d.at(s3d.box("top_end", w=w, d=rail, h=h), on=s3d.grid(nx=1, ny=2, py=d-rail))
    mid = s3d.box("top_crossbar", w=w, d=rail, h=h)
    s3d.join(panel, sides, ends, mid)
    s3d.material(panel, "pine", color="#96764e")
    return s3d.group("lid", panel)
