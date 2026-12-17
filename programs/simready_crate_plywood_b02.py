# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-crate_plywood_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "crate_plywood_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/crate_plywood_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    frame_placed = frame()
    end_panel_placed = s3d.at(end_panel(), y=-448, z=100)
    back_panel_placed = s3d.at(back_panel(), y=445, z=100)
    side_panel_placed = s3d.at(side_panel(), x=446, z=100)
    side_panel_image = s3d.transform(s3d.copy(side_panel_placed), mirror="x")
    lid_placed = s3d.at(lid(), z=950)
    floor_panel_placed = s3d.at(floor_panel(), z=55)
    return s3d.assembly("crate", frame_placed, end_panel_placed, back_panel_placed, side_panel_placed, side_panel_image, lid_placed, floor_panel_placed)


def frame(w=994, d=1000, h=1012, post_w=86, post_d=60, rail=60, bottom=55, rail_top=106, upper=924, runner_d=132, core_w=900, core_d=880):
    core = s3d.at(s3d.box("backing", w=core_w, d=core_d, h=h-bottom-40), z=bottom)
    posts = s3d.at(s3d.box("corner_post", w=post_w, d=post_d, h=h-bottom), on=s3d.grid(nx=2, ny=2, px=w-post_w, py=d-post_d), z=bottom)
    low_front = s3d.at(s3d.box("lower_crossrail", w=w, d=rail, h=rail_top-bottom), on=s3d.grid(nx=1, ny=2, py=d-rail), z=bottom)
    low_side = s3d.at(s3d.box("lower_siderail", w=rail/2, d=d, h=rail_top-bottom), on=s3d.grid(nx=2, ny=1, px=w-rail/2), z=bottom)
    top_front = s3d.at(s3d.box("upper_crossrail", w=w, d=rail, h=h-upper), on=s3d.grid(nx=1, ny=2, py=d-rail), z=upper)
    top_side = s3d.at(s3d.box("upper_siderail", w=rail/2, d=d, h=h-upper), on=s3d.grid(nx=2, ny=1, px=w-rail/2), z=upper)
    runners = s3d.at(s3d.box("runner", w=w, d=runner_d, h=bottom+2), on=s3d.grid(nx=1, ny=2, py=d-runner_d))
    s3d.join(core, posts, low_front, low_side, top_front, top_side, runners)
    s3d.material(core, kind="painted_metal", color="#777b78")
    return s3d.group("frame_group", core)


def end_panel(w=830, d=50, h=830):
    panel = s3d.box("end_panel", w=w, d=d, h=h)
    s3d.material(panel, kind="painted_metal", color="#858884")
    return s3d.group("end_panel_group", panel)


def back_panel(w=830, d=50, h=830):
    panel = s3d.box("back_panel", w=w, d=d, h=h)
    s3d.material(panel, kind="painted_metal", color="#858884")
    return s3d.group("back_panel_group", panel)


def side_panel(w=50, d=890, h=830):
    panel = s3d.box("side_panel", w=w, d=d, h=h)
    s3d.material(panel, kind="painted_metal", color="#858884")
    return s3d.group("side_panel_group", panel)


def lid(w=944, d=900, h=35):
    panel = s3d.box("lid", w=w, d=d, h=h)
    s3d.material(panel, kind="painted_metal", color="#858884")
    return s3d.group("lid_group", panel)


def floor_panel(w=950, d=950, h=50):
    panel = s3d.box("floor_panel", w=w, d=d, h=h)
    s3d.material(panel, kind="painted_metal", color="#777b78")
    return s3d.group("floor_panel_group", panel)
