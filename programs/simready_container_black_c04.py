# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_black_c04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_black_c04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_black_c04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    body = s3d.at(framed_body(), z=0)
    posts = s3d.at(corner_post(), x=281, z=9)
    twin = s3d.transform(s3d.copy(posts), mirror="x")
    ribs = s3d.at(side_ribs(), x=92, z=16)
    ribs_twin = s3d.transform(s3d.copy(ribs), mirror="x")
    top = s3d.at(lid(), z=417.1)
    return s3d.assembly("crate", body, posts, twin, ribs, ribs_twin, top)


def framed_body(w=574, d=372, h=422, rail_w=600, rail_d=400, t=3, bottom=10, lower=43, upper=361, middle=394, lip=420, r=12):
    core = s3d.extrude("panels", s3d.rect(w=w, d=d, r=t), h=h)
    for z in (bottom, lower, upper, middle, lip):
        rail = s3d.at(s3d.extrude("wrap_rail", s3d.rect(w=rail_w, d=rail_d, r=r), h=t), z=z-t/2)
        core = s3d.join(core, rail)
    s3d.material(core, kind="plastic", color="#777b78", roughness=0.65)
    return s3d.group("framed_body", core)


def corner_post(w=38, d=400, h=410, rib_x=-26, end_x=12, end_y=155, t=3, reach=14, diag=17):
    solids = []
    for sign in (-1, 1):
        side = s3d.at(s3d.box("corner_side_rib", w=t, d=reach, h=h), x=rib_x, y=sign*(d/2-reach/2))
        end = s3d.at(s3d.box("end_rib", w=reach, d=t, h=h), x=end_x, y=sign*end_y)
        corner = s3d.at(s3d.box("corner_seam", w=diag, d=t, h=h), x=w/2-diag/2, y=sign*(d/2-diag/2), rz=sign*45)
        solids.extend([side, end, corner])
    for ob in solids:
        s3d.material(ob, kind="plastic", color="#858985", roughness=0.6)
    return s3d.group("corner_post", *solids)


def side_ribs(w=3, d=400, h=398, reach=14):
    rib = s3d.at(s3d.box("upright", w=w, d=reach, h=h), y=(d-reach)/2)
    back = s3d.at(s3d.copy(rib), y=-(d-reach)/2)
    s3d.material(rib, kind="plastic", color="#858985", roughness=0.6)
    s3d.material(back, kind="plastic", color="#858985", roughness=0.6)
    return s3d.group("side_ribs", rib, back)


def lid(w=600, d=400, h=11.8, plate=5, rim_w=578, rim_d=378, wall=3, r=7):
    top = s3d.extrude("top_plate", s3d.rect(w=w, d=d, r=r), h=plate)
    rim = s3d.extrude("raised_rim", s3d.rect(w=rim_w, d=rim_d, r=r), h=h)
    rim = s3d.cut(rim, s3d.extrude("rim_inside", s3d.rect(w=rim_w-2*wall, d=rim_d-2*wall, r=r-wall), h=h+wall))
    top = s3d.join(top, rim)
    s3d.material(top, kind="plastic", color="#858985", roughness=0.6)
    return s3d.group("lid", top)
