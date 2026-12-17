# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-equipment_airHoseReel_retractable_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "equipment_airHoseReel_retractable_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/equipment_airHoseReel_retractable_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def hose_reel():
    drum = s3d.at(wound_drum(), x=201.5, y=-2, z=181)
    plate = s3d.at(flange(), x=150, y=-2, z=144)
    twin = s3d.transform(s3d.copy(plate), mirror="x", x=403)
    yaw = -3
    dx = 201.5*(1-math.cos(math.radians(yaw)))-2*math.sin(math.radians(yaw))
    dy = -2*(1-math.cos(math.radians(yaw)))-201.5*math.sin(math.radians(yaw))
    plate = s3d.transform(plate, rz=yaw, x=dx, y=dy)
    twin = s3d.transform(twin, rz=yaw, x=dx, y=dy)
    arm = s3d.at(support(), x=274, y=66, z=154)
    guard = s3d.at(side_guard(), x=202, y=-193, z=258)
    guard = s3d.transform(guard, rz=yaw, x=dx, y=dy)
    return s3d.assembly("hose_reel", drum, plate, twin, arm, guard)


def wound_drum(w=94, d=294, h=294, bore=218, turns=7, hose=14, web=4, axle=90, back=-44, inner_wire=8, shaft_d=52, shaft_l=50, outer_wire=10):
    core = s3d.at(s3d.tube("drum", d=bore+web*2, d_in=bore, h=w), x=-w/2, z=h/2, ry=90, rz=-3)
    disk = s3d.at(s3d.cylinder("drum_web", d=bore+web, h=web), x=-web/2, z=h/2, ry=90, rz=-3)
    backplate = s3d.at(s3d.cylinder("back_plate", d=bore+web*2, h=web), x=back, z=h/2, ry=90, rz=-3)
    boss = s3d.at(s3d.cylinder("shaft_housing", d=axle, h=w/5), x=-web/2, z=h/2, ry=90, rz=-3)
    shaft = s3d.at(s3d.cylinder("shaft", d=shaft_d, h=shaft_l), x=hose, z=h/2, ry=90, rz=-3)
    rings = []
    for i in range(turns):
        end_reduction = hose if i in (0,turns-1) else 0
        for diameter, wire in [(d-hose-end_reduction,outer_wire), (d-hose*4,inner_wire)]:
            ring = s3d.at(s3d.torus("hose_turn", d=diameter, d_wire=wire), x=-w/2+i*(w-hose)/(turns-1)+(hose-wire)/2, z=h/2, ry=90, rz=-3)
            rings.append(ring)
    tail = s3d.wire("hose_tail", path=s3d.spline([(-60,0,h/2),(-60,40,h/2-12),(-60,70,h/2-75),(-58,32,h/2-112),(-50,-20,h/2-120)]), d=hose)
    for solid in [core,disk,backplate,boss,shaft]:
        s3d.material(solid, "painted_metal", color="#a72b22")
    for ring in rings+[tail]:
        s3d.material(ring, "rubber", color="#303337")
    return s3d.group("wound_drum", core, disk, backplate, boss, shaft, rings, tail)


def flange(w=17, d=368, h=368, inner=112, middle=125, lip=174, t=3):
    profile = s3d.poly([(inner,8),(middle,1),(lip,1),(lip+4,-4),(d/2,-4),(d/2,2),(lip+4,4),(lip,4),(middle,4),(inner,11)])
    solid = s3d.at(s3d.revolve("stepped_flange", profile), z=h/2, ry=90)
    s3d.material(solid, "painted_metal", color="#a72b22")
    hub_placed = s3d.at(hub(), x=-9, z=164.5)
    return s3d.group("flange", solid, hub_placed)


def hub(w=25, d=39, h=39):
    axle = s3d.at(s3d.cylinder("axle", d=d/2, h=w), x=-w/2, z=h/2, ry=90)
    boss = s3d.at(s3d.cylinder("boss", d=d, h=w/3), x=w/2-w/3, z=h/2, ry=90)
    solid = s3d.join(axle, boss)
    s3d.material(solid, "steel", color="#777b80")
    return s3d.group("hub", solid)


def support(w=22, d=180, h=190, t=5, strip=6, crown=243, shoulder=130):
    outline = s3d.poly([(-shoulder,h-50),(-shoulder,crown-20),(-d/3,crown),(0,crown-8),(d/4,h-25),(d/2,25),(d/2,0),(d/2-35,0),(-d/4,h-65)])
    arm = s3d.at(s3d.extrude("arm_plate", outline, h=t), x=-w/2, rx=90, rz=90)
    edge = s3d.wire("raised_edges", path=[(0,-d/4,h-55),(0,d/2-28,12)], d=strip)
    edge2 = s3d.at(s3d.copy(edge), y=14)
    boss = s3d.at(s3d.cylinder("bearing", d=44, h=w), x=-w/2, y=-66, z=174, ry=90)
    solid = s3d.transform(s3d.join(arm, edge, edge2, boss), rz=-3, x=3.4)
    s3d.material(solid, "painted_metal", color="#a72b22")
    foot_placed = s3d.at(foot(), x=-62, y=65)
    return s3d.group("support", solid, foot_placed)


def foot(w=142, d=86, h=28, t=4, socket=52):
    solid = s3d.extrude("foot_plate", s3d.rect(w=w, d=d, r=t), h=t)
    lip = s3d.at(s3d.box("foot_lip", w=w, d=t, h=h/3), y=d/2-t/2, z=t/2)
    lip2 = s3d.transform(s3d.copy(lip), mirror="y")
    solid = s3d.at(s3d.join(solid, lip, lip2), z=h/2, rx=14)
    boss = s3d.at(s3d.cylinder("outlet_socket", d=socket, h=h), x=-5, y=6, z=-h/2)
    solid = s3d.join(solid, boss)
    s3d.material(solid, "painted_metal", color="#a72b22")
    ribbed_stem_placed = s3d.at(ribbed_stem(), x=-5, y=6, z=-154)
    return s3d.group("foot", solid, ribbed_stem_placed)


def ribbed_stem(w=20, d=28, h=154, stem=13, pitch=9):
    solid = s3d.wire("hanging_hose", path=s3d.spline([(0,-d/4,0),(0,0,h/3),(0,0,h*2/3),(0,-d/3,h)]), d=stem)
    ribs = []
    for i in range(int(h/pitch)):
        z = (i+0.5)*pitch
        rib = s3d.at(s3d.torus("stem_rib", d=stem, d_wire=3), y=-d/4*(1-z/h), z=z)
        ribs.append(rib)
    s3d.material(solid, "rubber", color="#242629")
    for rib in ribs:
        s3d.material(rib, "rubber", color="#242629")
    return s3d.group("ribbed_stem", solid, ribs)


def side_guard(w=132, d=31, h=140, t=4, rib=8, reach=185, yaw=3):
    face = s3d.at(s3d.box("guard_face", w=w, d=t, h=h), y=-d/2+t/2)
    side = s3d.at(s3d.box("guard_cheek", w=t, d=reach, h=h), x=w/2-t/2, y=-d/2+reach/2)
    other = s3d.at(s3d.box("guard_return", w=t, d=d, h=h), x=-w/2+t/2)
    bars = []
    for i in range(3):
        bar = s3d.at(s3d.box("guard_rib", w=w, d=rib, h=rib), y=-d/2, z=h*(i+1)/5)
        bars.append(bar)
    solid = s3d.transform(s3d.join(face, side, other, bars), rz=yaw, x=10, y=0.5)
    s3d.material(solid, "painted_metal", color="#a72b22")
    return s3d.group("side_guard", solid)
