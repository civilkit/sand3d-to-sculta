# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-desk_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "desk_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/desk_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def desk():
    top = s3d.at(desktop(), z=724)
    frame = s3d.at(underframe(), z=670)
    return s3d.assembly("desk", top, frame)


def desktop(w=802, d=1803, h=36, r=40):
    top = s3d.extrude("top", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.fillet(top, r=2, edges="top")
    s3d.material(top, kind="oak", color="#b29773")
    return s3d.group("desktop", top)


def underframe(w=578, d=1647, h=54, rail_w=18, rail_h=40, rail_x=88, bar_t=7, bar_drop=54):
    rail = s3d.at(s3d.box("rail", w=rail_w, d=d-bar_t*2, h=rail_h), x=rail_x, z=h-rail_h)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    bar = s3d.extrude("mount", s3d.poly([(-w/2, h), (w/2,h), (w/2,h-12), (rail_x,h-bar_drop), (-rail_x,h-bar_drop), (-w/2,h-12)]), h=bar_t)
    bar = s3d.at(bar, y=d/2, rx=90)
    other = s3d.transform(s3d.copy(bar), mirror="y")
    s3d.material([rail,twin,bar,other], kind="painted_metal", color="#424548")
    end = s3d.at(end_support(), y=-772, z=-670)
    opposite = s3d.at(opposite_support(), y=772, z=-670)
    return s3d.group("underframe", rail, twin, bar, other, end, opposite)


def end_support(w=533, d=78, h=700, foot_h=26, post_w=97, post_d=54, post_top=507, stem_d=4, stem_x=45, stem_y=23):
    foot = s3d.extrude("foot", s3d.rect(w=w, d=d, r=12), h=foot_h)
    s3d.chamfer(foot, d=4, edges="top")
    post = s3d.at(s3d.extrude("upright", s3d.rect(w=post_w, d=post_d, r=4), h=post_top-foot_h+1), z=foot_h-1)
    stems = s3d.at(s3d.cylinder("stem", d=stem_d, h=h-post_top+1), on=s3d.grid(nx=2, ny=2, px=stem_x*2, py=stem_y*2), z=post_top-1)
    s3d.material([foot,post], kind="painted_metal", color="#424548")
    s3d.material(stems, kind="chrome", color="#bfc2c4")
    return s3d.group("end_support", foot, post, stems)


def opposite_support(w=533, d=78, h=700, foot_h=26, post_w=97, post_d=54, post_top=507, stem_d=4, stem_x=45, stem_y=23):
    foot = s3d.extrude("foot", s3d.rect(w=w, d=d, r=12), h=foot_h)
    s3d.chamfer(foot, d=4, edges="top")
    post = s3d.at(s3d.extrude("upright", s3d.rect(w=post_w, d=post_d, r=4), h=post_top-foot_h+1), z=foot_h-1)
    stems = s3d.at(s3d.cylinder("stem", d=stem_d, h=h-post_top+1), on=s3d.grid(nx=2, ny=2, px=stem_x*2, py=stem_y*2), z=post_top-1)
    s3d.material([foot,post], kind="painted_metal", color="#424548")
    s3d.material(stems, kind="chrome", color="#bfc2c4")
    return s3d.group("opposite_support", foot, post, stems)
