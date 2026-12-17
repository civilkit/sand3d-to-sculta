# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    frame = s3d.at(support_frame(), y=-3, z=0.8)
    return s3d.assembly("pallet", frame)


def support_frame(w=1000, d=1005, h=121.2, runner_w=100, board_t=20, block_d=80, block_h=80, pitch_y=462):
    runners = s3d.at(s3d.box("bottom_runner", w=runner_w, d=d, h=board_t), on=s3d.grid(nx=3, px=(w-runner_w)/2))
    blocks = s3d.at(s3d.box("spacer", w=runner_w, d=block_d, h=block_h+1), on=s3d.grid(nx=3, ny=3, px=(w-runner_w)/2, py=pitch_y), z=board_t-0.5)
    rails = s3d.at(s3d.box("cross_board", w=w, d=block_d+2, h=h-board_t-block_h+0.5), on=s3d.grid(nx=1, ny=3, py=pitch_y), z=board_t+block_h-0.5)
    frame = s3d.join(runners[0], runners[1:], blocks, rails)
    s3d.material(frame, kind="pine", color="#b99b70")
    deck = s3d.at(deck_boards(), y=3, z=h-0.4)
    return s3d.group("support_frame", frame, deck)


def deck_boards(w=1000, d=1200, h=20.8, slat_w=100, count=8):
    boards = s3d.at(s3d.box("deck_slat", w=slat_w, d=d, h=h), on=s3d.grid(nx=count, px=(w-slat_w)/(count-1)))
    for board in boards:
        s3d.material(board, kind="pine", color="#b99b70")
    return s3d.group("deck_boards", boards)
