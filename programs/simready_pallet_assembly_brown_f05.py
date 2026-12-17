# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_brown_f05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_brown_f05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_brown_f05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_load():
    base = s3d.at(pallet(), x=0, y=0, z=0)
    load = s3d.at(packages(), x=4, y=-12, z=120)
    return s3d.assembly("pallet_load", base, load)


def pallet(w=1060, d=1059, h=120, bottom_t=20, deck_t=21, runner_w=38, board_d=109, runner_pitch=507, overlap=10):
    bottoms = s3d.at(s3d.box("bottom_board", w=w-4, d=board_d, h=bottom_t), on=s3d.grid(nx=1, ny=3, py=(d-board_d)/2))
    runners = s3d.at(s3d.box("runner", w=runner_w, d=d-14, h=h-bottom_t-deck_t+2), on=s3d.grid(nx=3, px=runner_pitch), z=bottom_t-1)
    decks = []
    for y in (-461, -281, -96, 104, 293, 473):
        board = s3d.at(s3d.box("deck_board", w=w-2, d=board_d, h=deck_t+overlap), y=y, z=h-deck_t)
        decks.append(board)
    solid = s3d.join(bottoms[0], bottoms[1:], runners, decks)
    s3d.material(solid, "pine", color="#a1845e")
    return s3d.group("pallet", solid)


def packages(w=943, d=974, h=464, step=17, split_y=-30, column=316, drop=22):
    rear_d = split_y+d/2
    front_d = d-rear_d
    rear = s3d.at(s3d.box("high_packages", w=w-16, d=rear_d+1, h=h), x=8, y=-d/2+rear_d/2)
    front = s3d.at(s3d.box("low_packages", w=w, d=front_d+1, h=h-step), y=split_y+front_d/2)
    solid = s3d.join(rear, front)
    notch = s3d.at(s3d.box("top_step", w=column+1, d=front_d+2, h=drop+1), x=-w/2+column/2, y=split_y+front_d/2+1, z=h-step-drop)
    solid = s3d.cut(solid, notch)
    s3d.material(solid, "plastic", color="#b49364")
    outer_band_placed = s3d.at(outer_band(), x=-295, y=12, z=-24)
    middle_band_placed = s3d.at(middle_band(), x=-48, y=12, z=-24)
    end_band_placed = s3d.at(end_band(), x=339, y=12, z=-24)
    return s3d.group("packages", solid, outer_band_placed, middle_band_placed, end_band_placed)


def outer_band(w=33, d=1054, h=492, t=6, step=17):
    band = band_shape(w=w, d=d, h=h, t=t, step=step)
    return s3d.group("outer_band", band)


def band_shape(w, d, h, t, step):
    edge = d/2
    top_edge = edge-28
    transition = -30
    outline = s3d.poly([(-edge,0),(edge,0),(top_edge,h-step),(transition,h-step),(transition,h),(-top_edge,h)])
    inside = s3d.poly([(-edge+t,t),(edge-t,t),(top_edge-t,h-step-t),(transition-t,h-step-t),(transition-t,h-t),(-top_edge+t,h-t)])
    band = s3d.extrude("packing_band", outline, h=w)
    tool = s3d.at(s3d.extrude("band_void", inside, h=w+2), z=-1)
    band = s3d.cut(band, tool)
    band = s3d.at(band, x=-w/2, rx=90, rz=90)
    s3d.material(band, "plastic", color="#424645")
    return band


def middle_band(w=33, d=1054, h=492, t=6, step=17):
    band = band_shape(w=w, d=d, h=h, t=t, step=step)
    return s3d.group("middle_band", band)


def end_band(w=33, d=1054, h=492, t=6, step=17):
    band = band_shape(w=w, d=d, h=h, t=t, step=step)
    return s3d.group("end_band", band)
