# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(undercarriage(), z=0)
    deck = s3d.at(crosspieces(), z=99)
    return s3d.assembly("pallet", base, deck)


def undercarriage(w=798.3, d=1200, h=101, runner_w=100, runner_h=20, block_d=80):
    runners = s3d.at(s3d.box("runner", w=runner_w, d=d, h=runner_h), on=s3d.grid(nx=3, px=(w-runner_w)/2))
    blocks = s3d.at(s3d.box("support", w=runner_w, d=block_d, h=h-runner_h+1), on=s3d.grid(nx=3, ny=3, px=(w-runner_w)/2, py=(d-block_d)/2), z=runner_h-1)
    for solid in runners + blocks:
        s3d.material(solid, "pine", color="#b79565")
    return s3d.group("undercarriage", runners, blocks)


def crosspieces(w=798.3, d=1200, h=22, board_d=80):
    solid = s3d.at(s3d.box("crossboard", w=w, d=board_d, h=h), on=s3d.grid(nx=1, ny=3, py=(d-board_d)/2))
    for board in solid:
        s3d.material(board, "pine", color="#b79565")
    central_deck_board_placed = s3d.at(central_deck_board(), z=21)
    intermediate_deck_board_placed = s3d.at(intermediate_deck_board(), x=174.6, z=21)
    intermediate_deck_board_image = s3d.transform(s3d.copy(intermediate_deck_board_placed), mirror="x")
    outer_deck_board_placed = s3d.at(outer_deck_board(), x=349.1, z=21)
    outer_deck_board_image = s3d.transform(s3d.copy(outer_deck_board_placed), mirror="x")
    return s3d.group("crosspieces", solid, central_deck_board_placed, intermediate_deck_board_placed, intermediate_deck_board_image, outer_deck_board_placed, outer_deck_board_image)


def central_deck_board(w=100, d=1200, h=22.7):
    board = s3d.box("central_deck_board", w=w, d=d, h=h)
    s3d.material(board, "pine", color="#b79565")
    return s3d.group("central_deck_board", board)


def intermediate_deck_board(w=100, d=1200, h=22.7):
    board = s3d.box("intermediate_deck_board", w=w, d=d, h=h)
    s3d.material(board, "pine", color="#b79565")
    return s3d.group("intermediate_deck_board", board)


def outer_deck_board(w=100, d=1200, h=22.7):
    board = s3d.box("outer_deck_board", w=w, d=d, h=h)
    s3d.material(board, "pine", color="#b79565")
    return s3d.group("outer_deck_board", board)
