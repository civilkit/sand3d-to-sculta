# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-computer_monitor_office_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "computer_monitor_office_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/computer_monitor_office_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def monitor():
    base = s3d.at(circular_base(), z=0)
    stand = s3d.at(upright(), y=19, z=4)
    return s3d.assembly("monitor", base, stand)


def circular_base(d=172.2, h=5.2):
    solid = s3d.cylinder("base", d=d, h=h)
    s3d.material(solid, "plastic", color="#343436")
    return s3d.group("circular_base", solid)


def upright(w=40, d=30, h=116, foot=3):
    solid = s3d.extrude("stand", s3d.rect(w=w, d=d, r=foot), h=h)
    shoe = s3d.extrude("foot", s3d.rect(w=w+foot, d=d+foot, r=foot), h=foot)
    solid = s3d.join(solid, shoe)
    s3d.material(solid, "plastic", color="#343436")
    housing = s3d.at(rear_housing(), y=-4, z=87)
    return s3d.group("upright", solid, housing)


def rear_housing(w=542, d=38, h=108, bow=15, shoulder=75, tip=14, recess_w=118, recess_h=42, recess_x=-115, recess_z=39, recess_floor=3):
    outline = s3d.poly([(-w/2, -d/2), (w/2, -d/2), (w/2, 0), s3d.spline([(w/2, 0), (w/4, bow*0.75), (0, bow), (-w/4, bow*0.75), (-w/2, 0)]), (-w/2, -d/2)])
    solid = s3d.extrude("housing", outline, h=h)
    slope = s3d.poly([(-d/2, 0), (d/2, 0), (d/2, shoulder), (0, h-tip/4), (-tip, h), (-d/2, h)])
    tool = s3d.at(s3d.extrude("shoulder", slope, h=w, both=True), rx=90, rz=90)
    solid = s3d.intersect(solid, tool)
    recess = s3d.at(s3d.extrude("rear_recess", s3d.rect(w=recess_w, d=recess_h, r=2), h=d), x=recess_x, y=recess_floor, z=recess_z, rx=-90)
    solid = s3d.cut(solid, recess)
    s3d.material(solid, "plastic", color="#29292b")
    panel = s3d.at(screen(), y=-15)
    return s3d.group("rear_housing", solid, panel)


def screen(w=542, d=7, h=303.2):
    solid = s3d.box("screen", w=w, d=d, h=h)
    s3d.material(solid, "glass", color="#17191c", roughness=0.25)
    return s3d.group("screen", solid)
