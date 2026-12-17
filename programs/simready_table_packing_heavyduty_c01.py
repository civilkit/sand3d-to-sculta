# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-table_packing_heavyduty_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "table_packing_heavyduty_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/table_packing_heavyduty_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def worktable():
    top = s3d.at(tabletop(), z=948.1)
    frame = s3d.at(upper_frame(), z=895)
    return s3d.assembly("worktable", top, frame)


def tabletop(w=1829, d=1219, h=46, r=20):
    solid = s3d.box("top", w=w, d=d, h=h)
    solid = s3d.fillet(solid, r=r, edges="all")
    s3d.material(solid, "brushed_steel", color="#929596")
    return s3d.group("tabletop", solid)


def upper_frame(w=1807, d=762, h=58, rail=51, end_w=61, end_h=34):
    beam = s3d.at(s3d.box("long_rail", w=w, d=rail, h=h), y=(d-rail)/2)
    other = s3d.at(s3d.copy(beam), y=-(d-rail)/2)
    end = s3d.at(s3d.box("end_rail", w=end_w, d=d, h=end_h), x=(w-end_w)/2, z=h-end_h)
    image = s3d.transform(s3d.copy(end), mirror="x")
    solid = s3d.join(beam, other, end, image)
    s3d.material(solid, "brushed_steel", color="#85898a")
    leg_frame_placed = s3d.at(leg_frame(), x=876, z=-895)
    leg_frame_image = s3d.transform(s3d.copy(leg_frame_placed), mirror="x")
    lower_shelf_placed = s3d.at(lower_shelf(), z=-580.5)
    return s3d.group("upper_frame", solid, leg_frame_placed, leg_frame_image, lower_shelf_placed)


def leg_frame(w=115, d=809, h=902, foot_d=95, foot_h=7, pitch=711, leg=51, inner=45, transition=253):
    foot = s3d.box("foot", w=w, d=foot_d, h=foot_h)
    foot = s3d.fillet(foot, r=3, edges="side")
    lower = s3d.at(s3d.box("lower_leg", w=inner, d=inner, h=transition), z=foot_h/2)
    upper = s3d.at(s3d.box("upper_leg", w=leg, d=leg, h=h-transition), z=transition)
    solid = s3d.join(foot, lower, upper)
    s3d.material(solid, "brushed_steel", color="#85898a")
    front = s3d.at(solid, y=-pitch/2)
    back = s3d.at(s3d.copy(front), y=pitch/2)
    return s3d.group("leg_frame", front, back)


def lower_shelf(w=1779, d=704, h=39, t=3, edge_h=32, end_w=23):
    sheet = s3d.at(s3d.box("shelf_sheet", w=w, d=d, h=t), z=h-t)
    edge = s3d.at(s3d.box("shelf_lip", w=w, d=t, h=edge_h), y=(d-t)/2, z=h-edge_h)
    other = s3d.at(s3d.copy(edge), y=-(d-t)/2)
    end = s3d.at(s3d.box("shelf_end", w=end_w, d=d, h=h), x=(w-end_w)/2)
    image = s3d.transform(s3d.copy(end), mirror="x")
    solid = s3d.join(sheet, edge, other, end, image)
    s3d.material(solid, "brushed_steel", color="#929596")
    return s3d.group("lower_shelf", solid)
