# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_brown_f06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_brown_f06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_brown_f06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    body = s3d.at(crate_body(), y=5, z=110)
    ledge = s3d.at(lower_ledge(), y=5, z=90)
    straps = s3d.at(face_straps(), x=264, y=5, z=115)
    twin = s3d.transform(s3d.copy(straps), mirror="x", x=42)
    runner = s3d.at(outer_runner(), x=358, y=6, z=10)
    image = s3d.transform(s3d.copy(runner), mirror="x")
    middle = s3d.at(middle_runner(), y=6, z=10)
    boards = s3d.at(bottom_crossboards(), y=171.5)
    return s3d.assembly("crate", body, ledge, straps, twin, runner, image, middle, boards)


def crate_body(w=782, d=784, h=785):
    body = s3d.box("wooden_case", w=w, d=d, h=h)
    s3d.material(body, "pine", color="#ad885d")
    return s3d.group("crate_body", body)


def lower_ledge(w=750, board_d=91, h=22, pitch=163):
    board = s3d.box("deck_board", w=w, d=board_d, h=h)
    boards = s3d.at(board, on=s3d.grid(nx=1, ny=5, py=pitch))
    s3d.material(boards, "pine", color="#a18057")
    return s3d.group("lower_ledge", boards)


def face_straps(w=48, d=784, h=770, t=4, tab_w=32, tab_h=5, tab_d=12, tab_z=305):
    strip = s3d.box("steel_band", w=w, d=t, h=h)
    front = s3d.at(strip, y=-(d+t)/2)
    back = s3d.at(s3d.copy(front), y=(d+t)/2)
    tab = s3d.box("bent_tab", w=tab_w, d=tab_d, h=tab_h)
    tab_front = s3d.at(tab, y=-(d+tab_d)/2+t/2, z=h-tab_z)
    tab_back = s3d.at(s3d.copy(tab_front), y=(d+tab_d)/2-t/2, z=tab_z)
    s3d.join(front, tab_front)
    s3d.join(back, tab_back)
    s3d.material(front, "steel", color="#777a7c")
    s3d.material(back, "steel", color="#777a7c")
    return s3d.group("face_straps", front, back)


def outer_runner(w=27, d=744, h=90):
    runner = s3d.box("outer_skid", w=w, d=d, h=h)
    s3d.material(runner, "pine", color="#937650")
    return s3d.group("outer_runner", runner)


def middle_runner(w=27, d=744, h=90):
    runner = s3d.box("middle_skid", w=w, d=d, h=h)
    s3d.material(runner, "pine", color="#937650")
    return s3d.group("middle_runner", runner)


def bottom_crossboards(w=747, d=90, h=21, pitch=327):
    board = s3d.box("foot_board", w=w, d=d, h=h)
    boards = s3d.at(board, on=s3d.grid(nx=1, ny=2, py=pitch))
    s3d.material(boards, "pine", color="#937650")
    return s3d.group("bottom_crossboards", boards)
