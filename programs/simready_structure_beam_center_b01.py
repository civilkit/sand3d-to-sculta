# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_center_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_center_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_center_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def frame():
    bottom = s3d.at(bottom_rail(), x=-26.61, y=-26.77)
    ends = s3d.at(end_uprights(), x=-26.61, y=-26.77, z=63.6)
    return s3d.assembly("frame", bottom, ends)


def bottom_rail(w=177.4, d=2000, h=105.3, foot_h=63.6, step_w=83, r=5):
    foot = s3d.box("foot", w=w, d=d, h=foot_h)
    s3d.fillet(foot, r=r, edges="all")
    step = s3d.at(s3d.box("step", w=step_w, d=d, h=h-foot_h+r), z=foot_h-r)
    s3d.fillet(step, r=r, edges="all")
    solid = s3d.join(foot, step)
    s3d.material(solid, kind="painted_metal", color="#808080")
    return s3d.group("bottom_rail", solid)


def end_uprights(w=123, d=2000, h=444.1, web_w=83, flange_d=20, post_d=163, opening_d=1725, opening_h=360.7, corner_r=25, edge_r=5):
    flange = s3d.at(s3d.box("end_flange", w=w, d=flange_d, h=h), y=(d-flange_d)/2)
    web = s3d.at(s3d.box("end_web", w=web_w, d=post_d, h=h), y=(d-post_d)/2)
    solid = s3d.join(flange, web)
    tool = s3d.extrude("opening", s3d.rect(w=opening_d, d=opening_h, r=corner_r), h=w*2, both=True)
    tool = s3d.at(tool, z=h/2, rx=90, rz=90)
    solid = s3d.cut(solid, tool)
    s3d.fillet(solid, r=edge_r, edges="all")
    other = s3d.transform(s3d.copy(solid), mirror="y")
    s3d.material(solid, kind="painted_metal", color="#808080")
    s3d.material(other, kind="painted_metal", color="#808080")
    top = s3d.at(top_rail(), z=402.4)
    return s3d.group("end_uprights", solid, other, top)


def top_rail(w=177.4, d=2000, h=105.3, cap_h=63.6, step_w=83, r=5):
    cap = s3d.at(s3d.box("cap", w=w, d=d, h=cap_h), z=h-cap_h)
    s3d.fillet(cap, r=r, edges="all")
    step = s3d.box("underside_step", w=step_w, d=d, h=h-cap_h+r)
    s3d.fillet(step, r=r, edges="all")
    solid = s3d.join(cap, step)
    s3d.material(solid, kind="painted_metal", color="#808080")
    return s3d.group("top_rail", solid)
