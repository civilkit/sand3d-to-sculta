# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_b03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_b03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_b03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(bottom_rails(), z=0)
    blocks = s3d.at(support_blocks(), z=28)
    return s3d.assembly("pallet", base, blocks)


def bottom_rails(w=1717, d=191, h=30, outer_y=864.5, inner_y=331.5):
    boards = []
    for y in (-outer_y, -inner_y, inner_y, outer_y):
        board = s3d.at(s3d.box("bottom_board", w=w, d=d, h=h), y=y)
        s3d.material(board, "pine", color="#b99b70")
        boards.append(board)
    return s3d.group("bottom_rails", *boards)


def support_blocks(w=158, d=191, h=110, pitch=780, outer_y=864, inner_y=331.5):
    blocks = []
    for y in (-outer_y, -inner_y, inner_y, outer_y):
        row = s3d.at(s3d.box("support_block", w=w, d=d, h=h), on=s3d.grid(nx=3, px=pitch), y=y)
        s3d.material(row, "pine", color="#b99b70")
        blocks.append(row)
    cross = s3d.at(cross_boards(), z=h-2)
    return s3d.group("support_blocks", *blocks, cross)


def cross_boards(w=156, d=1925, h=36, pitch=780):
    boards = s3d.at(s3d.box("cross_board", w=w, d=d, h=h), on=s3d.grid(nx=3, px=pitch))
    s3d.material(boards, "pine", color="#b99b70")
    deck = s3d.at(deck_slats(), z=h-1)
    solid = s3d.join(boards[0], *boards[1:], *deck.children)
    return s3d.group("cross_boards", solid)


def deck_slats(w=1717, outer_d=191, inner_d=132, h=37.6, outer_y=866, y1=-625, y2=-374, y3=-125, y4=120, y5=370, y6=612):
    boards = []
    for y in (-outer_y, outer_y):
        board = s3d.at(s3d.box("edge_slat", w=w, d=outer_d, h=h), y=y)
        s3d.material(board, "pine", color="#b99b70")
        boards.append(board)
    for y in (y1, y2, y3, y4, y5, y6):
        board = s3d.at(s3d.box("deck_slat", w=w, d=inner_d, h=h), y=y)
        s3d.material(board, "pine", color="#b99b70")
        boards.append(board)
    return s3d.group("deck_slats", *boards)
