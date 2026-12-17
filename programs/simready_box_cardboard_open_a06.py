# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_open_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_open_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_open_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bin():
    base = s3d.at(floor(), y=0.93)
    return s3d.assembly("bin", base)


def floor(w=611, d=505.9, h=4):
    solid = s3d.box("floor", w=w, d=d, h=h)
    s3d.material(solid, "plastic", color="#808080")
    back = s3d.at(back_wall(), y=250.88)
    front = s3d.at(front_wall(), y=-249.02)
    end = s3d.at(end_wall(), x=302.5)
    twin = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.group("floor", solid, back, front, end, twin)


def back_wall(w=599, h=302.4, t=14, lean=12):
    profile = s3d.poly([(2,0), (2-lean,h-5), (-3-lean,h), (2-lean-t,h-5), (2-t,4)])
    wall = s3d.at(s3d.extrude("back", profile, h=w), x=-w/2, rx=90, rz=90)
    s3d.material(wall, "plastic", color="#808080")
    return s3d.group("back_wall", wall)


def front_wall(w=599, h=143, t=14, lean=12):
    profile = s3d.poly([(-1,0), (-1+lean,h-5), (4+lean,h), (-1+lean+t,h-5), (-1+t,4)])
    wall = s3d.at(s3d.extrude("front", profile, h=w), x=-w/2, rx=90, rz=90)
    s3d.material(wall, "plastic", color="#808080")
    return s3d.group("front_wall", wall)


def end_wall(w=6, d=493, h=296, low=138, shoulder=-118):
    profile = s3d.poly([(-d/2,0), (d/2,0), (d/2,h), (shoulder,h), (-d/2,low)])
    wall = s3d.at(s3d.extrude("end", profile, h=w), x=-w/2, rx=90, rz=90)
    s3d.material(wall, "plastic", color="#808080")
    return s3d.group("end_wall", wall)
