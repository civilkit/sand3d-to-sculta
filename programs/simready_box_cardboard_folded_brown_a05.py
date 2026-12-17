# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_brown_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_brown_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_brown_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet_stack():
    base = s3d.at(bottom_sheet(), x=17, y=0, z=0)
    return s3d.assembly("sheet_stack", base)


def bottom_sheet(w=890, d=668, t=5.1, flare=60, rise=140, end_span=589, side_span=800, opposite_rise=110, front_rise=82, back_rise=120):
    bed = s3d.box("bed", w=w, d=d, h=t)
    a = s3d.at(margin(span=end_span, run=flare, rise=opposite_rise, t=t), x=w/2-t, y=end_span/2-8, z=0)
    b = s3d.at(margin(span=end_span, run=flare, rise=rise, t=t), x=-w/2+t, y=-end_span/2-14, rz=180, z=0)
    c = s3d.at(margin(span=side_span, run=flare, rise=back_rise, t=t), x=-side_span/2-29, y=d/2-t, rz=90, z=0)
    e = s3d.at(margin(span=side_span, run=flare, rise=front_rise, t=t), x=side_span/2-24, y=-d/2+t, rz=-90, z=0)
    s3d.material(bed, "plastic", color="#a58f70")
    stack = s3d.at(stacked_sheets(), x=0, y=0, z=t/2)
    return s3d.group("bottom_sheet", bed, a, b, c, e, stack)


def margin(span, run, rise, t):
    profile = s3d.poly([(0,0), (t,0), (run+t,rise), (run,rise)])
    ob = s3d.extrude("upturned_margin", profile, h=span)
    ob = s3d.at(ob, rx=90)
    s3d.material(ob, "plastic", color="#a58f70")
    return ob


def stacked_sheets(w=888, d=666, h=313, count=28, groove=1.3, upper_z=207, upper_turn=-1.8, upper_x=-6, upper_y=-8):
    core = s3d.box("stack_core", w=w-2*groove, d=d-2*groove, h=upper_z+groove)
    cap = s3d.box("upper_core", w=w-2*groove, d=d-2*groove, h=h-upper_z)
    cap = s3d.at(cap, x=upper_x, y=upper_y, z=upper_z, rz=upper_turn)
    s3d.join(core, cap)
    for i in range(count):
        sheet = s3d.box("sheet", w=w, d=d, h=h/count-groove)
        s3d.chamfer(sheet, d=groove/2, edges="top")
        if i*h/count >= upper_z:
            sheet = s3d.at(sheet, x=upper_x, y=upper_y, z=i*h/count, rz=upper_turn)
        else:
            sheet = s3d.at(sheet, z=i*h/count)
        s3d.join(core, sheet)
    s3d.material(core, "plastic", color="#b6aa93")
    return s3d.group("stacked_sheets", core)
