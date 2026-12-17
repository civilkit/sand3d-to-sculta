# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_open_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_open_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_open_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tray():
    floor_placed = s3d.at(floor(), z=0)
    back_wall_placed = s3d.at(back_wall(), y=249)
    front_wall_placed = s3d.at(front_wall(), y=-246)
    side_wall_placed = s3d.at(side_wall(), x=309)
    side_wall_image = s3d.transform(s3d.copy(side_wall_placed), mirror="x")
    return s3d.assembly("tray", floor_placed, back_wall_placed, front_wall_placed, side_wall_placed, side_wall_image)


def floor(w=612, d=504, h=6):
    ob = s3d.box("floor", w=w, d=d, h=h)
    s3d.material(ob, "plastic", color="#808080")
    return s3d.group("floor_group", ob)


def back_wall(w=612, d=14, h=302):
    ob = s3d.box("back_wall", w=w, d=d, h=h)
    s3d.material(ob, "plastic", color="#808080")
    return s3d.group("back_wall_group", ob)


def front_wall(w=612, d=8, h=142):
    ob = s3d.box("front_wall", w=w, d=d, h=h)
    s3d.material(ob, "plastic", color="#808080")
    return s3d.group("front_wall_group", ob)


def side_wall(t=6, d=500, h=296, low=140, break_y=-124, lean=8):
    ob = s3d.loft("side_wall",
        s3d.station(z=0, w=t, d=d, x=-lean/2, n=100),
        s3d.station(z=low, w=t, d=d, x=0, n=100),
        s3d.station(z=h, w=t, d=d/2-break_y, x=lean/2, y=(d/2+break_y)/2, n=100))
    s3d.material(ob, "plastic", color="#808080")
    return s3d.group("side_wall_group", ob)
