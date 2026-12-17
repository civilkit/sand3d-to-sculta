# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tool_cutting_hobbyknife_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tool_cutting_hobbyknife_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tool_cutting_hobbyknife_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def handle():
    # Measured common axis and bottom elevations of the grip and neck, in millimetres.
    main = s3d.at(grip(), x=-4.61, y=50.45, z=0.09)
    stem = s3d.at(neck(), x=-4.61, y=13.45, z=2.35)
    return s3d.assembly("handle", main, stem)


def grip(w=16.02, d=63, flat_h=10, ramp=8, flat_start=0, edge=0.6, tab_y=-22.45, tab_h=3):
    solid = s3d.at(s3d.cylinder("grip", d=w, h=d), y=-d/2, z=w/2, rx=-90)
    solid = s3d.fillet(solid, r=edge)
    upper = s3d.poly([(-ramp, w), (flat_start, (w+flat_h)/2), (d/2+edge, (w+flat_h)/2), (d/2+edge, w+edge), (-ramp, w+edge)])
    lower = s3d.poly([(-ramp, 0), (flat_start, (w-flat_h)/2), (d/2+edge, (w-flat_h)/2), (d/2+edge, -edge), (-ramp, -edge)])
    a = s3d.at(s3d.extrude("upper_flat", upper, h=w+edge, both=True), rx=90, rz=90)
    b = s3d.at(s3d.extrude("lower_flat", lower, h=w+edge, both=True), rx=90, rz=90)
    solid = s3d.cut(solid, a, b)
    s3d.material(solid, "rubber", color="#343638")
    tab = s3d.at(side_tab(h=tab_h), y=tab_y, z=(w-tab_h)/2)
    return s3d.group("grip_group", solid, tab)


def neck(w=11.5, d=12, h=11.5):
    solid = s3d.at(s3d.cylinder("neck", d=w, h=d), y=-d/2, z=h/2, rx=-90)
    s3d.material(solid, "steel", color="#777a7c")
    shaft_placed = s3d.at(shaft(), y=-57.2, z=-0.25)
    return s3d.group("neck_group", solid, shaft_placed)


def shaft(w=12, d=103.8, h=12, rim=0.4):
    solid = s3d.cylinder("shaft", d=w, h=d)
    solid = s3d.fillet(solid, r=rim)
    solid = s3d.at(solid, y=-d/2, z=h/2, rx=-90)
    s3d.material(solid, "brushed_steel", color="#96999b")
    return s3d.group("shaft_group", solid)


def side_tab(w=21.96, d=7, h=3, r=1):
    solid = s3d.extrude("tab", s3d.rect(w=w, d=d, r=r), h=h)
    solid = s3d.fillet(solid, r=r/2, edges="top bottom")
    s3d.material(solid, "plastic", color="#505356")
    return s3d.group("side_tab_group", solid)
