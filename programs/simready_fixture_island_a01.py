# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-fixture_island_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "fixture_island_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/fixture_island_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cabinet():
    cap = s3d.at(top(), x=46.3, y=-50.3, z=872)
    ends = s3d.at(end_frame(), x=-539.2, y=-50.3)
    twin = s3d.transform(s3d.copy(ends), mirror="x", x=92.6)
    panel = s3d.at(back(), x=46.3, y=-42, z=179)
    lower = s3d.at(bottom_shelf(), x=46.3, y=109, z=179)
    upper = s3d.at(middle_shelf(), x=46.3, y=109, z=500)
    result = s3d.assembly("cabinet", cap, ends, twin, panel, lower, upper)
    return s3d.transform(result, rz=-0.5)


def top(w=1241, d=631, h=28.4, apron_h=59, apron_t=17, rear_inset=30, board_d=112, board_t=11):
    cap = s3d.box("top", w=w, d=d, h=h)
    s3d.fillet(cap, r=3)
    apron = s3d.at(s3d.box("rear_apron", w=w-70, d=apron_t, h=apron_h), y=-d/2+rear_inset, z=-apron_h+1)
    board = s3d.at(s3d.box("underboard", w=w-70, d=board_d, h=board_t), y=-d/2+board_d/2+rear_inset, z=-board_t+1)
    wood = s3d.join(cap, apron, board)
    s3d.material(wood, "oak", color="#79634b")
    return s3d.group("top", wood)


def end_frame(w=48, d=610, h=872, foot_h=179, foot_w=30, panel_t=35, rail_h=59):
    post = s3d.loft("post", s3d.station(z=0, w=foot_w, d=foot_w, n=8), s3d.station(z=foot_h, w=w, d=w, n=8), s3d.station(z=h, w=w, d=w, n=8))
    post = s3d.at(post, y=-(d-w)/2)
    other = s3d.at(s3d.copy(post), y=(d-w)/2)
    panel = s3d.at(s3d.box("end_panel", w=panel_t, d=d-w, h=h-foot_h), z=foot_h)
    rail = s3d.at(s3d.box("bottom_rail", w=w, d=d-w, h=rail_h), z=foot_h)
    frame = s3d.join(post, other, panel, rail)
    s3d.material(frame, "oak", color="#79634b")
    return s3d.group("end_frame", frame)


def back(w=1125, d=13, h=693, rail_d=20, rail_h=59):
    panel = s3d.at(s3d.box("back_panel", w=w, d=d, h=h-rail_h), z=rail_h)
    rail = s3d.box("back_rail", w=w, d=rail_d, h=rail_h+1)
    panel = s3d.join(panel, rail)
    s3d.material(panel, "oak", color="#79634b")
    return s3d.group("back", panel)


def bottom_shelf(w=1125, d=288, h=76, t=17, fascia_d=17, fascia_h=60):
    board = s3d.at(s3d.box("lower_board", w=w, d=d, h=t), z=h-t)
    fascia = s3d.at(s3d.box("lower_fascia", w=w, d=fascia_d, h=fascia_h), y=d/2-fascia_d/2-5)
    board = s3d.join(board, fascia)
    s3d.material(board, "oak", color="#79634b")
    return s3d.group("bottom_shelf", board)


def middle_shelf(w=1125, d=288, h=76, t=17, fascia_d=17, fascia_h=60):
    board = s3d.at(s3d.box("middle_board", w=w, d=d, h=t), z=h-t)
    fascia = s3d.at(s3d.box("middle_fascia", w=w, d=fascia_d, h=fascia_h), y=d/2-fascia_d/2-5)
    board = s3d.join(board, fascia)
    s3d.material(board, "oak", color="#79634b")
    return s3d.group("middle_shelf", board)
