# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-storage_tire_rack_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "storage_tire_rack_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/storage_tire_rack_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bed_frame():
    base = s3d.at(support_frame(), x=-25.4, y=-22.9, z=99)
    head = s3d.at(end_frame(), x=-25.4, y=-1122.9, z=0)
    foot = s3d.at(opposite_end_frame(), x=-25.4, y=1077.1, z=0)
    return s3d.assembly("bed_frame", base, head, foot)


def support_frame(w=885, d=2259, h=72, rail_w=52, inner=41, inner_pitch=365, cross_d=46, cross_h=32, cross_pitch=1088):
    rail = s3d.at(s3d.box("side_rail", w=rail_w, d=d, h=h), x=(w-rail_w)/2)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    spine = s3d.at(s3d.box("inner_rail", w=inner, d=d, h=inner), x=inner_pitch/2, z=(h-inner)/2)
    spine_twin = s3d.transform(s3d.copy(spine), mirror="x")
    span = (w-rail_w-inner_pitch)/2
    bar = s3d.box("crossbar", w=span, d=cross_d, h=cross_h)
    bars = s3d.at(bar, on=s3d.grid(nx=2, ny=2, px=(w-rail_w+inner_pitch)/2, py=cross_pitch), z=(h-cross_h)/2)
    frame = s3d.group("support_frame", rail, twin, spine, spine_twin, bars)
    s3d.material(frame, kind="painted_metal", color="#55595b")
    return frame


def end_frame(w=928.8, d=106, h=1025, pitch=833, post_w=63, post_d=69, sleeve_w=78, sleeve_d=85, sleeve_h=234, foot_w=97, foot_h=13, cap_w=70, cap_d=76, cap_h=12, beam_d=59, beam_h=55, beam_z=108, bar_d=49, bar_h=31, bar_z=342, top_z=926, brace_l=885, brace_d=38, brace_h=33, brace_z=635, brace_angle=29):
    post = s3d.at(s3d.box("post", w=post_w, d=post_d, h=h-foot_h-cap_h), x=pitch/2, z=foot_h)
    sleeve = s3d.at(s3d.box("sleeve", w=sleeve_w, d=sleeve_d, h=sleeve_h), x=pitch/2, z=foot_h)
    foot = s3d.at(s3d.box("foot_plate", w=foot_w, d=d, h=foot_h), x=pitch/2)
    cap = s3d.at(s3d.box("post_cap", w=cap_w, d=cap_d, h=cap_h), x=pitch/2, z=h-cap_h)
    upright = s3d.join(post, sleeve, foot, cap)
    twin = s3d.transform(s3d.copy(upright), mirror="x")
    beam = s3d.at(s3d.box("end_beam", w=pitch, d=beam_d, h=beam_h), z=beam_z)
    low = s3d.at(s3d.box("opening_bar", w=pitch, d=bar_d, h=bar_h), z=bar_z)
    high = s3d.at(s3d.box("top_bar", w=pitch, d=bar_d, h=bar_h), z=top_z)
    brace = s3d.at(s3d.box("diagonal", w=brace_l, d=brace_d, h=brace_h), z=brace_z-brace_h/2, ry=brace_angle)
    frame = s3d.group("end_frame", upright, twin, beam, low, high, brace)
    s3d.material(frame, kind="painted_metal", color="#55595b")
    return frame


def opposite_end_frame(w=928.8, d=106, h=1025):
    frame = end_frame(w=w, d=d, h=h)
    return s3d.group("opposite_end_frame", frame)
