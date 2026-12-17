# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-electricalSystem_battery_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "electricalSystem_battery_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/electricalSystem_battery_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def industrial_deck():
    # Measured world placements: enclosure centre, plate-bank foot, edge-rail foot, and spine foot.
    frame_origin = (2.78, 10.73, 0)
    plate_origin = (132.78, 10.73, 124)
    rail_origin = (254.18, 10.73, 133)
    spine_origin = (2.78, 10.73, 114)
    base = s3d.at(box_frame(), x=frame_origin[0], y=frame_origin[1], z=frame_origin[2])
    plates = s3d.at(top_plate_bank(), x=plate_origin[0], y=plate_origin[1], z=plate_origin[2])
    twin = s3d.transform(s3d.copy(plates), mirror="x", x=2*frame_origin[0])
    rail = s3d.at(edge_rail(), x=rail_origin[0], y=rail_origin[1], z=rail_origin[2])
    rail_twin = s3d.transform(s3d.copy(rail), mirror="x", x=2*frame_origin[0])
    channel = s3d.at(center_channel(), x=spine_origin[0], y=spine_origin[1], z=spine_origin[2])
    return s3d.assembly("industrial_deck", base, plates, twin, rail, rail_twin, channel)


def box_frame(w=514.8, d=959, h=135, floor=6, slot=12, pitch=156.7, groove=16, groove_x=58, wall=5, end_depth=9, ribs=7, rib_w=10, cavity_x=33.5, cavity_w=23, cavity_z=69, cavity_h=43, cavity_pitch=21, cavity_d=6, upper_w=31, upper_h=19):
    body = s3d.box("body", w=w, d=d, h=h)
    tool = s3d.box("cross_channels", w=w-wall*2, d=slot, h=h)
    tools = s3d.at(tool, on=s3d.grid(nx=1, ny=5, py=pitch), z=floor)
    body = s3d.cut(body, tools)
    tool = s3d.box("long_channels", w=groove, d=d-wall*2, h=h)
    tools = s3d.at(tool, on=s3d.grid(nx=2, px=groove_x*2), z=floor)
    body = s3d.cut(body, tools)
    recess = s3d.box("end_recess", w=(w-rib_w)/ribs-rib_w, d=end_depth*2, h=h-wall*4)
    tools = s3d.at(recess, on=s3d.grid(nx=ribs, ny=2, px=(w-rib_w)/ribs, py=d), z=wall*2)
    body = s3d.cut(body, tools)
    tool = s3d.box("spine_undercut", w=upper_w, d=pitch-slot-wall*2, h=upper_h)
    tools = s3d.at(tool, on=s3d.grid(nx=2, ny=6, px=cavity_x*2, py=pitch), z=cavity_z+cavity_h)
    body = s3d.cut(body, tools)
    for index in range(-2, 3):
        tool = s3d.box("spine_cavity", w=cavity_w, d=cavity_d, h=cavity_h+wall)
        tools = s3d.at(tool, on=s3d.grid(nx=2, ny=6, px=cavity_x*2, py=pitch).move(y=index*cavity_pitch), z=cavity_z)
        body = s3d.cut(body, tools)
    s3d.material(body, kind="painted_metal", color="#626761")
    return s3d.group("box_frame", body)


def top_plate_bank(w=236, d=966, h=30, pitch=156.7, plate_w=141, plate_d=143, skin=4, top=11, block_w=48, block_d=95, block_h=12, bar=8, tab_w=24, tab_d=17):
    plate = s3d.box("plate", w=plate_w, d=plate_d, h=skin)
    plates = s3d.at(plate, on=s3d.grid(nx=1, ny=6, py=pitch), x=w/2-plate_w/2-15, z=top-skin)
    inner = s3d.box("inner_plate", w=w-plate_w-15, d=plate_d, h=skin)
    inners = s3d.at(inner, on=s3d.grid(nx=1, ny=6, py=pitch), x=-plate_w/2, z=top-skin)
    block = s3d.box("raised_pad", w=block_w, d=block_d, h=block_h)
    pads = s3d.at(block, on=s3d.grid(nx=1, ny=6, py=pitch), x=-plate_w/2, z=top-1)
    cross = s3d.box("crossbar", w=w-15, d=bar, h=h-top-3)
    crosses = s3d.at(cross, on=s3d.grid(nx=1, ny=7, py=pitch), z=top-1)
    tab = s3d.box("tabs", w=tab_w, d=tab_d, h=h-top)
    tabs = s3d.at(tab, on=s3d.grid(nx=1, ny=7, py=pitch), x=-w/2+tab_w/2, z=top-1)
    group = s3d.group("top_plate_bank", plates, inners, pads, crosses, tabs)
    s3d.material(group, kind="painted_metal", color="#626761")
    return group


def edge_rail(w=12, d=959, h=24.8, t=3, pitch=156.7, tab_d=20):
    rail = s3d.box("rail", w=t, d=d, h=h)
    rail = s3d.at(rail, x=w/2-t/2)
    lip = s3d.box("lip", w=w, d=d, h=t)
    tab = s3d.box("edge_tabs", w=w, d=tab_d, h=h)
    tabs = s3d.at(tab, on=s3d.grid(nx=1, ny=7, py=pitch))
    rail = s3d.join(rail, lip, tabs)
    s3d.material(rail, kind="painted_metal", color="#626761")
    return s3d.group("edge_rail", rail)


def center_channel(w=36, d=974.6, h=42, t=4, pitch=156.7, bridge=25):
    base = s3d.box("channel_floor", w=w, d=d, h=t)
    sides = s3d.at(s3d.box("channel_sides", w=t, d=d, h=h/2), on=s3d.grid(nx=2, px=w-t))
    bars = s3d.at(s3d.box("bridges", w=w, d=bridge, h=h/2), on=s3d.grid(nx=1, ny=6, py=pitch))
    body = s3d.join(base, sides, bars)
    s3d.material(body, kind="painted_metal", color="#626761")
    return s3d.group("center_channel", body)