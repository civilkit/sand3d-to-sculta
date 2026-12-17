# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_drum_wood_recycled_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_drum_wood_recycled_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_drum_wood_recycled_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(underdeck(), z=0)
    outer = s3d.at(perimeter_stringer(), x=581, z=19)
    outer_image = s3d.transform(s3d.copy(outer), mirror="x")
    inner = s3d.at(interior_stringer(), x=75, z=19)
    inner_image = s3d.transform(s3d.copy(inner), mirror="x")
    deck = s3d.at(top_deck(), z=99)
    return s3d.assembly("pallet", base, outer, outer_image, inner, inner_image, deck)


def underdeck(w=1192, d=1196, h=21, edge_d=108, middle_d=78, edge_y=542, middle_y=212, bevel=1.5):
    boards = []
    for y, depth in ((edge_y, edge_d), (-edge_y, edge_d), (middle_y, middle_d), (-middle_y, middle_d)):
        board = s3d.box("bottom_board", w=w, d=depth, h=h)
        board = s3d.chamfer(board, d=bevel)
        s3d.material(board, kind="pine", color="#b69a72")
        boards.append(s3d.at(board, y=y))
    return s3d.group("underdeck", *boards)


def perimeter_stringer(w=28, d=1190, h=82, bevel=1):
    beam = s3d.box("perimeter_beam", w=w, d=d, h=h)
    beam = s3d.chamfer(beam, d=bevel)
    s3d.material(beam, kind="pine", color="#b69a72")
    return s3d.group("perimeter_stringer", beam)


def interior_stringer(w=32, d=1190, h=82, bevel=1):
    beam = s3d.box("interior_beam", w=w, d=d, h=h)
    beam = s3d.chamfer(beam, d=bevel)
    s3d.material(beam, kind="pine", color="#b69a72")
    return s3d.group("interior_stringer", beam)


def top_deck(w=1192, d=1196, h=21, board_d=76, pitch=140, start_y=-214, front_y=-536, front_d=120, back_y=539, back_d=108, extra_y=-354, extra_d=74, bevel=1.5):
    boards = []
    for y, depth in ((front_y, front_d), (back_y, back_d), (extra_y, extra_d)):
        board = s3d.box("edge_board", w=w, d=depth, h=h)
        board = s3d.chamfer(board, d=bevel)
        s3d.material(board, kind="pine", color="#b69a72")
        boards.append(s3d.at(board, y=y))
    board = s3d.box("deck_board", w=w, d=board_d, h=h)
    board = s3d.chamfer(board, d=bevel)
    s3d.material(board, kind="pine", color="#b69a72")
    boards.append(s3d.at(board, on=s3d.grid(nx=1, ny=5, py=pitch).move(y=start_y + pitch * 2)))
    return s3d.group("top_deck", *boards)
