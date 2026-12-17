# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-storage_tire_rack_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "storage_tire_rack_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/storage_tire_rack_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def rack():
    end = s3d.at(end_frame(), y=-1058)
    rail = s3d.at(long_rail(), x=278, z=318)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    far = s3d.at(opposite_end_frame(), y=1058)
    return s3d.assembly("rack", end, rail, twin, far)


def end_frame(w=600, d=102, h=2172, post_pitch=540, t=11, foot_w=80, foot_d=134, foot_h=8, tie_w=533, tie_d=55, tie_h=20, tie_z=93, bay=955, brace_w=20, brace_rise=846, brace_run=520, brace_z=148):
    frame = frame_structure(w=w, d=d, h=h, post_pitch=post_pitch, t=t, foot_w=foot_w, foot_d=foot_d, foot_h=foot_h, tie_w=tie_w, tie_d=tie_d, tie_h=tie_h, tie_z=tie_z, bay=bay, brace_w=brace_w, brace_rise=brace_rise, brace_run=brace_run, brace_z=brace_z)
    return s3d.group("end_frame", frame)


def frame_structure(w, d, h, post_pitch, t, foot_w, foot_d, foot_h, tie_w, tie_d, tie_h, tie_z, bay, brace_w, brace_rise, brace_run, brace_z):
    a = -w/2
    b = -post_pitch/2
    c = a+(w-post_pitch)
    profile = s3d.poly([(c,-d/2),(a,-d/2),(a,d/2),(c,d/2),(c,d/2-t),(a+t,d/2-t),(a+t,-d/2+t),(c,-d/2+t)])
    post = s3d.extrude("folded_upright", profile, h=h)
    other = s3d.transform(s3d.copy(post), mirror="x")
    feet = s3d.at(s3d.box("foot", w=foot_w, d=foot_d, h=foot_h), x=-post_pitch/2)
    feet_image = s3d.transform(s3d.copy(feet), mirror="x")
    solids = [post, other, feet, feet_image]
    for level in range(3):
        solids.append(s3d.at(s3d.box("end_tie", w=tie_w, d=tie_d, h=tie_h), z=tie_z+level*bay-tie_h/2))
    length = math.hypot(brace_run, brace_rise)
    angle = math.degrees(math.atan2(brace_run, brace_rise))
    for level in range(2):
        sign = 1 if level else -1
        brace = s3d.box("diagonal", w=brace_w, d=tie_d, h=length)
        solids.append(s3d.at(brace, x=-sign*brace_run/2, z=brace_z+level*bay, ry=sign*angle))
    result = s3d.join(solids[0], solids[1:])
    s3d.material(result, kind="steel", color="#777a7b")
    return result


def long_rail(w=41, d=2116, h=106, pitch=735, t=11, bend=27, shoulder=90):
    a = -w/2
    b = w/2
    profile = s3d.poly([(a,0),(b,0),(b,bend),(a+t,shoulder-t),(b,shoulder-t),(b,h),(b-t,h),(b-t,shoulder),(a,shoulder),(a,shoulder-t),(b-t,bend-t),(b-t,t),(a,t)])
    rail = s3d.extrude("folded_rail", profile, h=d)
    rail = s3d.at(rail, y=d/2, rx=90)
    rails = [rail]
    for level in range(1,3):
        rails.append(s3d.transform(s3d.copy(rail), z=level*pitch))
    for piece in rails:
        s3d.material(piece, kind="steel", color="#777a7b")
    return s3d.group("long_rail", rails)


def opposite_end_frame(w=600, d=102, h=2172, post_pitch=540, t=11, foot_w=80, foot_d=134, foot_h=8, tie_w=533, tie_d=55, tie_h=20, tie_z=93, bay=955, brace_w=20, brace_rise=846, brace_run=520, brace_z=148):
    frame = frame_structure(w=w, d=d, h=h, post_pitch=post_pitch, t=t, foot_w=foot_w, foot_d=foot_d, foot_h=foot_h, tie_w=tie_w, tie_d=tie_d, tie_h=tie_h, tie_z=tie_z, bay=bay, brace_w=brace_w, brace_rise=brace_rise, brace_run=brace_run, brace_z=brace_z)
    return s3d.group("opposite_end_frame", frame)
