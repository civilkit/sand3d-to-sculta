# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_center_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_center_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_center_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def recessed_column():
    frame = s3d.at(recessed_frame(), z=0)
    lower = s3d.at(lower_cross_block(), z=0)
    upper = s3d.at(upper_cross_block(), z=1434)
    return s3d.assembly("recessed_column", frame, lower, upper)


def recessed_frame(w=600, d=270, h=1900, web=70, rail=51, r=14, blend=28, cap=50, low=350, step=541, middle=1243, high=1292, shoulder=1434, head=1550):
    body = s3d.box("frame", w=w, d=d, h=h)
    s3d.fillet(body, r=r)
    for bottom, top in [(cap,low),(low+cap,step),(step+cap,middle),(high,shoulder),(head,h-cap)]:
        for side in [-1,1]:
            tool = s3d.box("bay", w=w-2*rail, d=d, h=top-bottom)
            s3d.fillet(tool, r=blend)
            tool = s3d.at(tool, y=side*(web/2+d/2), z=bottom)
            s3d.cut(body, tool)
    s3d.material(body, kind="painted_metal", color="#777a78")
    return s3d.group("recessed_frame", body)


def lower_cross_block(w=270, d=600, h=400, web=100, cap=50, lip=46, end=17, r=14, blend=28, tab=59, tab_d=26, tab_y=180, tab_z=118, collar=44, collar_h=10):
    body = s3d.box("lower_block", w=w, d=d, h=h)
    s3d.fillet(body, r=r)
    for side in [-1,1]:
        tool = s3d.box("side_recess", w=w, d=d-2*(end+lip), h=h-2*cap)
        s3d.fillet(tool, r=blend)
        s3d.cut(body, s3d.at(tool, x=side*(web/2+w/2), z=cap))
        for tip in [-1,1]:
            slot = s3d.box("lip_relief", w=w, d=end*2, h=h-2*cap)
            s3d.fillet(slot, r=end/2)
            s3d.cut(body, s3d.at(slot, x=side*(web/2+w/2), y=tip*d/2, z=cap))
    for y in [-tab_y,tab_y]:
        for z in [tab_z,h-tab_z]:
            pin = s3d.at(s3d.cylinder("tab", d=tab_d, h=tab), x=web/2-1, y=y, z=z, ry=90)
            boss = s3d.at(s3d.cylinder("tab_root", d=collar, h=collar_h), x=web/2-1, y=y, z=z, ry=90)
            pin = s3d.join(pin, boss)
            image = s3d.transform(s3d.copy(pin), mirror="x")
            s3d.join(body, pin, image)
    s3d.material(body, kind="painted_metal", color="#777a78")
    return s3d.group("lower_cross_block", body)


def upper_cross_block(w=270, d=600, h=466, web=100, cap=50, lip=46, end=17, r=14, blend=28, heel=116, foot=55, neck=150, tab=59, tab_d=26, tab_y=180, tab_z=184, pitch=164, collar=44, collar_h=10):
    body = s3d.box("upper_block", w=w, d=d, h=h)
    s3d.fillet(body, r=r)
    for side in [-1,1]:
        tool = s3d.box("side_recess", w=w, d=d-2*(end+lip), h=h-cap-heel)
        s3d.fillet(tool, r=blend)
        s3d.cut(body, s3d.at(tool, x=side*(web/2+w/2), z=heel))
        trim = s3d.box("foot_relief", w=w, d=d+2*r, h=foot+blend)
        s3d.fillet(trim, r=r)
        s3d.cut(body, s3d.at(trim, x=side*(neck/2+w/2), z=-blend))
        for tip in [-1,1]:
            slot = s3d.box("lip_relief", w=w, d=end*2, h=h-cap-heel)
            s3d.fillet(slot, r=end/2)
            s3d.cut(body, s3d.at(slot, x=side*(web/2+w/2), y=tip*d/2, z=heel))
    for y in [-tab_y,tab_y]:
        for z in [tab_z,tab_z+pitch]:
            pin = s3d.at(s3d.cylinder("tab", d=tab_d, h=tab), x=web/2-1, y=y, z=z, ry=90)
            boss = s3d.at(s3d.cylinder("tab_root", d=collar, h=collar_h), x=web/2-1, y=y, z=z, ry=90)
            pin = s3d.join(pin, boss)
            image = s3d.transform(s3d.copy(pin), mirror="x")
            s3d.join(body, pin, image)
    s3d.material(body, kind="painted_metal", color="#777a78")
    return s3d.group("upper_cross_block", body)
