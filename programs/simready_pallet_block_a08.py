# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(lower_deck(), z=0.72)
    frame = s3d.at(support_frame(), z=20.5)
    return s3d.assembly("pallet", base, frame)


def lower_deck(w=999.5, d=1200, h=20, board_w=100, count=8):
    boards = s3d.at(s3d.box("bottom_board", w=board_w, d=d, h=h), on=s3d.grid(nx=count, px=(w-board_w)/(count-1)))
    s3d.material(boards, "pine", color="#b49a72")
    return s3d.group("lower_deck", boards)


def support_frame(w=999.5, d=80, h=122, length=1200, board_t=21, block_w=99):
    bottom = s3d.at(s3d.box("lower_crossboard", w=w, d=d, h=board_t), on=s3d.grid(nx=1, ny=3, py=(length-d)/2))
    top = s3d.at(s3d.box("upper_crossboard", w=w, d=d, h=board_t), on=s3d.grid(nx=1, ny=3, py=(length-d)/2), z=h-board_t)
    blocks = s3d.at(s3d.box("support_block", w=block_w, d=d-1, h=h-2*board_t+2), on=s3d.grid(nx=3, ny=3, px=(w-block_w)/2, py=(length-d)/2), z=board_t-1)
    solid = s3d.join(bottom[0], bottom[1:], top, blocks)
    s3d.material(solid, "pine", color="#b49a72")
    upper_deck_placed = s3d.at(upper_deck(), z=120.9)
    return s3d.group("support_frame", solid, upper_deck_placed)


def upper_deck(w=999.5, d=1200, h=20, board_w=100, count=8):
    boards = s3d.at(s3d.box("top_board", w=board_w, d=d, h=h), on=s3d.grid(nx=count, px=(w-board_w)/(count-1)))
    s3d.material(boards, "pine", color="#b49a72")
    return s3d.group("upper_deck", boards)
