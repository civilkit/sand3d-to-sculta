# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_b03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_b03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_b03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(bottom_runners(), z=0)
    blocks = s3d.at(support_blocks(), z=28)
    return s3d.assembly("pallet", base, blocks)


def bottom_runners(w=1717, board_d=191, h=30, outer_y=865, inner_y=331):
    boards = []
    for y in (-outer_y, -inner_y, inner_y, outer_y):
        board = s3d.at(s3d.box("runner", w=w, d=board_d, h=h), y=y)
        s3d.material(board, "pine", color="#b59368")
        boards.append(board)
    return s3d.group("bottom_runners", *boards)


def support_blocks(w=158, d=191, h=108.5, pitch=780, outer_y=865, inner_y=331, bevel=4):
    blocks = []
    for y in (-outer_y, -inner_y, inner_y, outer_y):
        block = s3d.chamfer(s3d.box("spacer", w=w, d=d, h=h), d=bevel)
        row = s3d.at(block, on=s3d.grid(nx=3, px=pitch), y=y)
        s3d.material(row, "pine", color="#aa885f")
        blocks.extend(row)
    strips = s3d.at(crosswise_strips(), z=108)
    return s3d.group("support_blocks", *blocks, strips)


def crosswise_strips(w=156, d=1925, h=36, pitch=780):
    strips = s3d.at(s3d.box("strip", w=w, d=d, h=h), on=s3d.grid(nx=3, px=pitch))
    s3d.material(strips, "pine", color="#b59368")
    deck = s3d.at(deck_boards(), z=35.4)
    solid = s3d.join(strips[0], *strips[1:], *deck.children)
    return s3d.group("crosswise_strips", solid)


def deck_boards(w=1717, outer_d=191, inner_d=131, h=37.2, outer_y=866, rows=(-625, -374, -125, 120, 370, 612), bevel=3):
    boards = []
    for y in (-outer_y, outer_y):
        board = s3d.at(s3d.chamfer(s3d.box("edge_board", w=w, d=outer_d, h=h), d=bevel), y=y)
        s3d.material(board, "pine", color="#c09c6d")
        boards.append(board)
    for y in rows:
        board = s3d.at(s3d.chamfer(s3d.box("deck_board", w=w, d=inner_d, h=h), d=bevel), y=y)
        s3d.material(board, "pine", color="#c09c6d")
        boards.append(board)
    return s3d.group("deck_boards", *boards)
