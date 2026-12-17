# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-electricalSystem_alternator_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "electricalSystem_alternator_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/electricalSystem_alternator_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def housing():
    body = s3d.at(main_housing(), y=-3)
    face = s3d.at(open_face(), y=34, z=9.4)
    cover = s3d.at(shaft_cover(), y=-43, z=7.9)
    rods = s3d.at(rim_rods(), x=60, y=26, z=14.9)
    twin = s3d.transform(s3d.copy(rods), mirror="x")
    return s3d.at(s3d.assembly("housing", body, face, cover, rods, twin), rz=2)


def main_housing(diameter=178, length=82, bore=144, barrel=154, vent_w=13, vent_h=29, rim_t=7, center=89.4, stator_d=142, stator_in=74, stator_h=49, back_d=160, shoulder_h=21, axle_d=15, boss_d=14, boss_r=81, rotor_h=45, liner_d=148, winding_w=18, winding_d=10, winding_h=14):
    barrel_solid = s3d.tube("barrel", d=barrel, d_in=bore, h=length)
    tool = s3d.box("vent", w=(barrel-bore)*2, d=vent_w, h=vent_h)
    tools = s3d.at(tool, on=s3d.ring(n=24, r=(barrel+bore)/4), z=(length-vent_h)/2)
    barrel_solid = s3d.cut(barrel_solid, tools)
    liner = s3d.at(s3d.tube("vent_floor", d=liner_d, d_in=stator_d, h=vent_h+2), z=(length-vent_h-2)/2)
    rim = s3d.tube("rim", d=diameter, d_in=bore, h=rim_t)
    rear = s3d.revolve("rear_shoulder", s3d.poly([(bore/2,0),(back_d/2+2,0),(back_d/2,shoulder_h),(bore/2,shoulder_h)]))
    rear = s3d.at(rear, z=length-shoulder_h)
    rotor = s3d.at(s3d.tube("inner_ring", d=72, d_in=58, h=rotor_h), z=(length-rotor_h)/2)
    stator = s3d.tube("stator", d=stator_d, d_in=stator_in, h=stator_h)
    slots = s3d.at(s3d.box("stator_slot", w=12, d=9, h=stator_h+2), on=s3d.ring(n=18, r=54), z=-1)
    stator = s3d.cut(stator, slots)
    stator = s3d.at(stator, z=(length-stator_h)/2)
    winding = s3d.extrude("end_winding", s3d.rect(w=winding_w, d=winding_d, r=3), h=winding_h)
    windings = s3d.at(winding, on=s3d.ring(n=18, r=54, start=10), z=6)
    winding2 = s3d.extrude("rear_winding", s3d.rect(w=winding_w, d=winding_d, r=3), h=winding_h)
    rear_windings = s3d.at(winding2, on=s3d.ring(n=18, r=54, start=10), z=length-winding_h-6)
    axle = s3d.cylinder("internal_axle", d=axle_d, h=length)
    bosses = s3d.at(s3d.cylinder("rod_boss", d=boss_d, h=shoulder_h), on=s3d.ring(n=6, r=boss_r))
    bosses2 = s3d.at(s3d.cylinder("rod_boss_rear", d=boss_d, h=shoulder_h), on=s3d.ring(n=6, r=boss_r), z=length-shoulder_h)
    barrel_solid = s3d.join(barrel_solid, bosses, bosses2, rim, rear, liner)
    body = s3d.group("casting", barrel_solid, rotor, stator, axle, windings, rear_windings)
    body = s3d.at(body, rx=90, y=length/2, z=center)
    s3d.material(body, kind="aluminium", color="#a5a6a5")
    return s3d.group("main_housing", body)


def open_face(diameter=146, depth=25, hub=49, rim_t=3, web=4, center=80, boss_d=16, arm_r=51, arm_offset=15):
    rim = s3d.at(s3d.tube("face_ring", d=diameter, d_in=diameter-2*rim_t, h=web), z=8)
    disk = s3d.cylinder("hub", d=hub, h=depth)
    arm = s3d.extrude("lateral_arm", s3d.poly([(hub/3,-arm_offset),(arm_r+12,-arm_offset-10),(arm_r+15,-arm_offset+5),(arm_r+8,-web),(hub/3,-web)]), h=depth/2)
    arm2 = s3d.transform(s3d.copy(arm), mirror="y")
    arm3 = s3d.transform(s3d.copy(arm), mirror="x")
    arm4 = s3d.transform(s3d.copy(arm2), mirror="x")
    support = s3d.at(s3d.box("upper_support", w=web, d=47, h=depth/2), x=28, y=47)
    support2 = s3d.transform(s3d.copy(support), mirror="x")
    bridge = s3d.at(s3d.box("upper_bridge", w=56, d=web, h=depth/2), y=47)
    bridge2 = s3d.at(s3d.copy(bridge), y=30)
    gusset = s3d.extrude("upper_gusset", s3d.poly([(28,30),(28,38),(63,22),(63,18)]), h=depth/2)
    gusset2 = s3d.transform(s3d.copy(gusset), mirror="x")
    bottom = s3d.at(s3d.box("rib_frame", w=56, d=web, h=depth), y=-58)
    top = s3d.at(s3d.copy(bottom), y=-24)
    boss = s3d.cylinder("mount", d=boss_d, h=depth/2+3)
    bosses = s3d.at(boss, on=s3d.grid(nx=2, ny=2, px=arm_r*2, py=arm_offset*2))
    plate = s3d.join(disk, rim, arm, arm2, arm3, arm4, support, support2, bridge, bridge2, gusset, gusset2, bottom, top, bosses)
    plate = s3d.at(plate, rx=90, y=depth/2, z=center)
    fins = []
    for x in range(-24, 25, 6):
        fin = s3d.at(s3d.box("lower_rib", w=2, d=depth, h=37), x=x, y=-1, z=20)
        fins.append(fin)
    s3d.material(plate, kind="aluminium", color="#a5a6a5")
    s3d.material(fins, kind="aluminium", color="#a5a6a5")
    return s3d.group("open_face", plate, fins)


def shaft_cover(diameter=163, depth=40, center=81.5, collar=90, collar_end=73, lug=13, shoulder_h=20, spoke_w=22):
    shoulder = s3d.revolve("shoulder", s3d.poly([(66,0),(diameter/2,0),(diameter/2-6,shoulder_h),(66,shoulder_h)]))
    neck = s3d.at(s3d.tube("inner_shoulder", d=96, d_in=80, h=18), z=7)
    bearing = s3d.at(s3d.cone("bearing", d=collar, d2=collar_end, h=depth-16), z=12)
    collar_solid = s3d.at(s3d.cylinder("bearing_collar", d=40, h=8), z=depth-8)
    brace = s3d.at(s3d.box("cover_web", w=48, d=spoke_w, h=18), x=51, z=4)
    braces = s3d.at(brace, on=s3d.ring(n=6, r=0, start=30))
    boss = s3d.cylinder("lug", d=lug, h=shoulder_h+2)
    bosses = s3d.at(boss, on=s3d.ring(n=6, r=diameter/2-2))
    cover = s3d.join(shoulder, neck, bearing, collar_solid, braces, bosses)
    cover = s3d.at(cover, rx=90, y=depth/2, z=center)
    s3d.material(cover, kind="aluminium", color="#a5a6a5")
    shaft_placed = s3d.at(shaft(), y=-33, z=68)
    return s3d.group("shaft_cover", cover, shaft_placed)


def shaft(diameter=27, length=38.8):
    rod = s3d.cylinder("shaft", d=diameter*0.8, h=length)
    collar = s3d.cylinder("shaft_collar", d=diameter, h=length/4)
    tip = s3d.at(s3d.extrude("hex_end", s3d.polygon(n=6, d=diameter), h=length/4), z=length*3/4)
    solid = s3d.join(rod, collar, tip)
    solid = s3d.at(solid, rx=90, y=length/2, z=diameter/2)
    s3d.material(solid, kind="steel", color="#898b8c")
    return s3d.group("shaft", solid)


def rim_rods(diameter=6.5, length=134, spread=40.5, rise=70.2):
    rod = s3d.cylinder("tie_rod", d=diameter, h=length)
    equator = s3d.at(rod, rx=90, x=21, y=length/2, z=74.5)
    upper = s3d.at(s3d.copy(equator), x=-21, z=74.5+rise)
    lower = s3d.at(s3d.copy(equator), x=-21, z=74.5-rise)
    s3d.material([equator, upper, lower], kind="steel", color="#939594")
    return s3d.group("rim_rods", equator, upper, lower)
