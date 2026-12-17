# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-equipment_alarm_siren_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "equipment_alarm_siren_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/equipment_alarm_siren_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sensor_mast():
    base = s3d.at(lower_sleeve(), y=-4)
    rods = s3d.at(exposed_rods(), x=-3, y=-4, z=1340)
    return s3d.assembly("sensor_mast", base, rods)


def lower_sleeve(w=64, d=126, h=1445, foot_w=80, foot_d=180, foot_h=116, sleeve_h=1232, pitch=71):
    a = s3d.at(s3d.cylinder("large_sleeve", d=w, h=sleeve_h), x=-3, y=35, z=foot_h/2)
    b = s3d.at(s3d.cylinder("small_sleeve", d=46, h=sleeve_h), y=-35, z=foot_h/2)
    web = s3d.at(s3d.box("web", w=22, d=pitch, h=sleeve_h), z=foot_h/2)
    foot = s3d.box("foot", w=foot_w, d=foot_d, h=foot_h)
    s3d.fillet(foot, r=5)
    collar = s3d.at(s3d.cylinder("collar", d=48, h=108), on=s3d.grid(nx=1, ny=2, py=pitch), z=h-108)
    clamp = s3d.at(s3d.box("clamp", w=28, d=198, h=145), x=26, z=h-160)
    result = s3d.group("lower_sleeve", a, b, web, foot, collar, clamp)
    s3d.material(result, "painted_metal", color="#555b60")
    return result


def exposed_rods(w=30, pitch=71, h=1720, coupling_h=110):
    rods = s3d.at(s3d.cylinder("rod", d=w, h=h), on=s3d.grid(nx=1, ny=2, py=pitch))
    collars = s3d.at(s3d.cylinder("rod_coupling", d=42, h=coupling_h), on=s3d.grid(nx=1, ny=2, py=pitch), z=h-225)
    s3d.material(rods, "chrome", color="#a7abad")
    s3d.material(collars, "painted_metal", color="#464b50")
    support = s3d.at(head_support(), x=10, y=-186, z=1672)
    leads = s3d.at(curved_leads(), x=-31, y=-52, z=1640)
    return s3d.group("exposed_rods", rods, collars, support, leads)


def head_support(w=190, d=465, h=232, tube_d=28):
    path = s3d.spline([(-8,150,0),(-8,125,60),(-8,55,83),(-8,-60,83),(-8,-190,83)])
    tube = s3d.wire("support_tube", path, d=tube_d)
    plate = s3d.at(s3d.box("mounting_plate", w=155, d=101, h=16), x=20, y=-151, z=204)
    bracket = s3d.at(s3d.box("upright", w=31, d=101, h=180), x=-70, y=-151, z=98)
    link = s3d.wire("support_joint", [(-8,-151,83),(-70,-151,110)], d=tube_d)
    s3d.material(tube, "chrome", color="#8d9497")
    s3d.material(link, "chrome", color="#8d9497")
    s3d.material(plate, "painted_metal", color="#555b60")
    s3d.material(bracket, "painted_metal", color="#555b60")
    head = s3d.at(lower_head(), x=-38, y=-151, z=288)
    return s3d.group("head_support", tube, plate, bracket, link, head)


def lower_head(w=110, d=352, h=200, radius=18):
    solid = s3d.box("lower_housing", w=w, d=d, h=h)
    s3d.fillet(solid, r=radius)
    neck = s3d.at(s3d.box("neck", w=w/2, d=d/2, h=35), z=h-5)
    s3d.material(solid, "painted_metal", color="#62696c")
    s3d.material(neck, "painted_metal", color="#464c50")
    upper = s3d.at(upper_head(), x=7, y=6, z=200)
    sensors = s3d.at(cylindrical_heads(), x=179, z=-141.5)
    return s3d.group("lower_head", solid, neck, upper, sensors)


def upper_head(w=126, d=510, h=225, r=24):
    solid = s3d.box("upper_housing", w=w, d=d, h=h)
    s3d.fillet(solid, r=r)
    s3d.material(solid, "painted_metal", color="#62696c")
    return s3d.group("upper_head", solid)


def cylindrical_heads(w=287, pitch=416, diameter=183, body_l=169, stem_d=110, rim=8):
    body = s3d.cylinder("sensor_body", d=diameter, h=body_l)
    s3d.fillet(body, r=5)
    stem = s3d.at(s3d.cylinder("sensor_stem", d=stem_d, h=w-body_l+rim), z=body_l-rim)
    rings = s3d.at(s3d.cylinder("end_rim", d=diameter+4, h=rim), on=s3d.grid(nx=1, ny=2, py=0)) if False else s3d.cylinder("end_rim", d=diameter+4, h=rim)
    sensor = s3d.group("sensor", body, stem, rings)
    sensor = s3d.at(sensor, ry=-90, x=w/2, z=diameter/2)
    pair = s3d.at(sensor, on=s3d.grid(nx=1, ny=2, py=pitch))
    s3d.material(pair, "painted_metal", color="#51585c")
    return s3d.group("cylindrical_heads", pair)


def curved_leads(w=70, d=220, h=470, wire_d=29):
    lead = s3d.wire("curved_lead", s3d.spline([(31,87,0),(0,87,100),(-12,86,200),(-12,80,350),(-12,25,420),(-12,-72,435)]), d=wire_d)
    inline = s3d.at(s3d.cylinder("inline_connector", d=44, h=110), x=-12, y=84, z=180)
    s3d.material(lead, "rubber", color="#34383b")
    s3d.material(inline, "painted_metal", color="#575e61")
    return s3d.group("curved_leads", lead, inline)
