# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_drum_wood_recycled_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_drum_wood_recycled_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_drum_wood_recycled_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(bottom_deck(), z=0)
    outer = s3d.at(outer_stringer(), x=580, z=20)
    outer_image = s3d.transform(s3d.copy(outer), mirror="x")
    inner = s3d.at(inner_stringer(), x=125, z=20)
    inner_image = s3d.transform(s3d.copy(inner), mirror="x")
    top = s3d.at(top_deck(), z=99)
    return s3d.assembly("pallet", base, outer, outer_image, inner, inner_image, top)


def bottom_deck(w=1190, d=2396, h=21, board_d=68, end_d=106, positions=(-573, -193, 0, 191, 570)):
    boards = []
    for y in positions:
        board = s3d.at(s3d.box("bottom_board", w=w, d=board_d, h=h), y=y)
        s3d.material(board, "pine", color="#b39973")
        boards.append(board)
    for y in (-(d-end_d)/2, (d-end_d)/2):
        board = s3d.at(s3d.box("bottom_end", w=w, d=end_d, h=h), y=y)
        s3d.material(board, "pine", color="#b39973")
        boards.append(board)
    return s3d.group("bottom_deck", *boards)


def outer_stringer(w=28, d=2392, h=81):
    beam = s3d.box("outer_beam", w=w, d=d, h=h)
    s3d.material(beam, "pine", color="#b39973")
    return s3d.group("outer_stringer", beam)


def inner_stringer(w=32, d=2392, h=81):
    beam = s3d.box("inner_beam", w=w, d=d, h=h)
    s3d.material(beam, "pine", color="#b39973")
    return s3d.group("inner_stringer", beam)


def top_deck(w=1190, h=21, board_d=76, end_d=110, end_y=1142, positions=(-977, -764, -572, -379, -190, 0, 191, 378, 573, 762, 954)):
    boards = []
    for y in positions:
        board = s3d.at(s3d.box("top_slat", w=w, d=board_d, h=h), y=y)
        s3d.material(board, "pine", color="#b39973")
        boards.append(board)
    for y in (-end_y, end_y):
        board = s3d.at(s3d.box("top_end", w=w, d=end_d, h=h), y=y)
        s3d.material(board, "pine", color="#b39973")
        boards.append(board)
    return s3d.group("top_deck", *boards)
