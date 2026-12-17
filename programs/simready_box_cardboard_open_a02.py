# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_open_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_open_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_open_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tray():
    base = s3d.at(floor(), z=0)
    back = s3d.at(back_wall(), y=245)
    front = s3d.at(front_wall(), y=-245)
    side = s3d.at(side_wall(), x=303)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    return s3d.assembly("tray", base, back, front, side, twin)


def floor(w=610, d=500, h=4):
    solid = s3d.box("floor", w=w, d=d, h=h)
    s3d.material(solid, kind="painted_metal", color="#888888")
    return s3d.group("floor", solid)


def back_wall(w=604, d=16, h=302.4):
    solid = s3d.box("back", w=w, d=d, h=h)
    s3d.material(solid, kind="painted_metal", color="#888888")
    return s3d.group("back_wall", solid)


def front_wall(w=604, d=16, h=140):
    solid = s3d.box("front", w=w, d=d, h=h)
    s3d.material(solid, kind="painted_metal", color="#888888")
    return s3d.group("front_wall", solid)


def side_wall(w=7, d=500, h=296, front_h=140, slope_y=-125):
    outline = s3d.poly(pts=[(-d/2, 0), (d/2, 0), (d/2, h), (slope_y, h), (-d/2, front_h)])
    solid = s3d.extrude("side", outline, h=w)
    solid = s3d.at(solid, rx=90, rz=90, x=-w/2)
    s3d.material(solid, kind="painted_metal", color="#888888")
    return s3d.group("side_wall", solid)
