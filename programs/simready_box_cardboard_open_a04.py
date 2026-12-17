# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_open_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_open_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_open_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tray():
    base = s3d.at(floor(), z=0)
    return s3d.assembly("tray", base)


def floor(w=614, d=504, h=10):
    base = s3d.box("floor", w=w, d=d, h=h)
    s3d.material(base, "plastic", color="#808080")
    back = s3d.at(back_wall(), y=246)
    front = s3d.at(front_wall(), y=-245)
    end = s3d.at(end_wall(), x=303)
    image = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.group("floor", base, back, front, end, image)


def back_wall(w=614, d=16, h=307):
    wall = s3d.box("back_wall", w=w, d=d, h=h)
    s3d.material(wall, "plastic", color="#808080")
    return s3d.group("back_wall", wall)


def front_wall(w=614, d=14, h=144):
    wall = s3d.box("front_wall", w=w, d=d, h=h)
    s3d.material(wall, "plastic", color="#808080")
    return s3d.group("front_wall", wall)


def end_wall(w=8, d=504, h=300, front_h=144, slope_y=-85):
    profile = s3d.poly([(-d/2, 0), (d/2, 0), (d/2, h), (slope_y, h), (-d/2, front_h)])
    wall = s3d.extrude("end_wall", profile, h=w)
    wall = s3d.at(wall, x=-w/2, rx=90, rz=90)
    s3d.material(wall, "plastic", color="#e6e6e6")
    return s3d.group("end_wall", wall)
