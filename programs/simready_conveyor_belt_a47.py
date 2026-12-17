# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-conveyor_belt_a47).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "conveyor_belt_a47" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/conveyor_belt_a47, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def conveyor():
    hub = s3d.at(junction(), x=960, y=-2680, z=597, rz=-2)
    approach = s3d.at(approach_wing(), x=-329, y=-2635, z=597, rz=-2)
    wing = s3d.at(supported_wing(), x=2134, y=-2721, z=597, rz=-2)
    branch = s3d.at(branch_deck(), x=995, y=-1243, z=597, rz=-2)
    return s3d.assembly('conveyor', hub, approach, wing, branch)


def junction(w=930, d=1000, h=200, rail_w=50, t=3, bar_w=30, bar_h=50, pitch=160):
    rails = s3d.at(channel('rail', length=w, width=rail_w, height=h, wall=t), on=s3d.grid(nx=1, ny=2, py=d-rail_w))
    bars = s3d.at(s3d.box('transfer_bars', w=bar_w, d=d-rail_w, h=bar_h), on=s3d.grid(nx=6, px=pitch), z=h-bar_h-25)
    ties = s3d.at(s3d.box('ties', w=w, d=35, h=35), on=s3d.grid(nx=1, ny=3, py=(d-rail_w)/2), z=50)
    ob = s3d.group('junction', rails, bars, ties)
    s3d.material(ob, 'steel', color='#888b8c')
    return ob


def channel(name, length, width, height, wall):
    profile = s3d.poly([(-width/2,0),(width/2,0),(width/2,height),(-width/2,height),(-width/2,height-wall),(width/2-wall,height-wall),(width/2-wall,wall),(-width/2,wall)])
    return s3d.at(s3d.extrude(name, profile, h=length), x=-length/2, rx=90, rz=90)


def approach_wing(w=1650, d=1000, h=200, roller_d=50, pitch=69, rail_w=50, t=3):
    rails = s3d.at(channel('side_channel', length=w, width=rail_w, height=h, wall=t), on=s3d.grid(nx=1, ny=2, py=d-rail_w))
    roller = s3d.at(s3d.cylinder('roller', d=roller_d, h=d-rail_w), y=(d-rail_w)/2, z=h-60, rx=90)
    rollers = s3d.at(roller, on=s3d.grid(nx=24, px=pitch))
    ob = s3d.group('approach_wing', rails, rollers)
    s3d.material(ob, 'steel', color='#999c9d')
    return ob


def supported_wing(w=1440, d=1000, h=200, roller_d=50, pitch=69, rail_w=50, t=3):
    rails = s3d.at(channel('side_channel', length=w, width=rail_w, height=h, wall=t), on=s3d.grid(nx=1, ny=2, py=d-rail_w))
    roller = s3d.at(s3d.cylinder('roller', d=roller_d, h=d-rail_w), y=(d-rail_w)/2, z=h-60, rx=90)
    rollers = s3d.at(roller, on=s3d.grid(nx=21, px=pitch))
    support = s3d.at(wing_end_support(), x=617, y=-20, z=-597)
    ob = s3d.group('supported_wing', rails, rollers, support)
    s3d.material(ob, 'steel', color='#999c9d')
    return ob


def wing_end_support(w=80, d=1080, h=1185, post_d=50, t=4, foot_w=200, foot_d=70, foot_t=5, beam_w=43, beam_h=68, low=107, high=528):
    posts = s3d.at(s3d.extrude('post', s3d.rect(w=w, d=post_d), h=h-foot_t), on=s3d.grid(nx=1, ny=2, py=d), z=foot_t)
    feet = s3d.at(s3d.box('feet', w=foot_w, d=foot_d, h=foot_t), on=s3d.grid(nx=1, ny=2, py=d))
    lowbar = s3d.at(s3d.box('low_crossbar', w=beam_w, d=d, h=beam_h), z=low)
    highbar = s3d.at(s3d.box('deck_crossbar', w=beam_w, d=d, h=beam_h), z=high)
    ob = s3d.group('wing_end_support', posts, feet, lowbar, highbar)
    s3d.material(ob, 'painted_metal', color='#777c7e')
    return ob


def branch_deck(w=1000, d=2000, h=200, roller_d=50, pitch=69, rail_w=50, t=3):
    rail = s3d.group('longitudinal_channel', s3d.transform(channel('side_channel', length=d, width=rail_w, height=h, wall=t), rz=90))
    rails = s3d.at(rail, on=s3d.grid(nx=2, px=w-rail_w))
    roller = s3d.at(s3d.cylinder('roller', d=roller_d, h=w-rail_w), x=-(w-rail_w)/2, z=h-60, ry=90)
    rollers = s3d.at(roller, on=s3d.grid(nx=1, ny=29, py=pitch))
    support = s3d.at(branch_end_support(), x=-4, y=889, z=-597)
    rods = s3d.at(floor_rods(), x=-19, y=-70, z=-597)
    ob = s3d.group('branch_deck', rails, rollers, support, rods)
    s3d.material(ob, 'steel', color='#999c9d')
    return ob


def branch_end_support(w=1080, d=80, h=1185, post_w=50, foot_w=70, foot_d=200, foot_t=5, beam_d=43, beam_h=68, low=107, high=528):
    posts = s3d.at(s3d.box('post', w=post_w, d=d, h=h-foot_t), on=s3d.grid(nx=2, px=w), z=foot_t)
    feet = s3d.at(s3d.box('feet', w=foot_w, d=foot_d, h=foot_t), on=s3d.grid(nx=2, px=w))
    lowbar = s3d.at(s3d.box('low_crossbar', w=w, d=beam_d, h=beam_h), z=low)
    highbar = s3d.at(s3d.box('deck_crossbar', w=w, d=beam_d, h=beam_h), z=high)
    ob = s3d.group('branch_end_support', posts, feet, lowbar, highbar)
    s3d.material(ob, 'painted_metal', color='#777c7e')
    return ob


def floor_rods(pitch=838, separation=58, length=1940, rod_d=25, level=47, tab_w=140, tab_d=126, tab_h=12):
    rod = s3d.at(s3d.cylinder('floor_rod', d=rod_d, h=length), y=length/2, z=level, rx=90)
    pair = s3d.at(rod, on=s3d.grid(nx=2, px=separation))
    rods = s3d.at(s3d.group('rod_pair', pair), on=s3d.grid(nx=2, px=pitch))
    tabs = s3d.at(s3d.box('end_tab', w=tab_w, d=tab_d, h=tab_h), on=s3d.grid(nx=2, px=pitch), y=-length/2, z=level-tab_h/2)
    ob = s3d.group('floor_rods', rods, tabs)
    s3d.material(ob, 'steel', color='#919698')
    return ob
