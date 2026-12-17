# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    base = s3d.at(body(), x=1.773, y=0.8755, z=1)
    lid = s3d.at(top(), x=1.773, y=0.8755, z=52.5)
    return s3d.assembly("enclosure", base, lid)


def body(w=150.1, d=160, h=52, wall=2, bevel=1.5):
    outer = s3d.box("housing", w=w, d=d, h=h)
    outer = s3d.fillet(outer, r=bevel)
    inside = s3d.box("interior", w=w-wall*2, d=d-wall*2, h=h)
    inside = s3d.at(inside, z=wall)
    outer = s3d.cut(outer, inside)
    s3d.material(outer, kind="plastic", color="#777777")
    return s3d.group("body_group", outer)


def top(w=149, d=159, h=5.44, plate=2, crown_w=31, crown_x=2.2, bevel=0.7):
    lid = s3d.box("lid", w=w, d=d, h=plate)
    lid = s3d.chamfer(lid, d=bevel, edges="top")
    profile = s3d.poly([(-crown_w/2, plate-bevel), (crown_w/2, plate-bevel), (0, h)])
    ridge = s3d.extrude("crown", profile, h=d-bevel*2)
    ridge = s3d.at(ridge, x=crown_x, y=d/2-bevel, rx=90)
    lid = s3d.join(lid, ridge)
    s3d.material(lid, kind="plastic", color="#777777")
    return s3d.group("top_group", lid)
