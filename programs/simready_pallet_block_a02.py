# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    frame = s3d.at(underframe(), z=100)
    return s3d.assembly("pallet", frame)


def underframe(w=998, d=1198, h=20, bearer_d=79, pitch=559):
    beams = s3d.at(s3d.box("bearer", w=w, d=bearer_d, h=h), on=s3d.grid(nx=1, ny=3, py=pitch))
    s3d.material(beams, kind="pine", color="#b69a71")
    middle = s3d.at(central_runner(), z=-100)
    edge = s3d.at(edge_runner(), x=449, z=-100)
    twin = s3d.transform(s3d.copy(edge), mirror="x")
    deck = s3d.at(deck_boards(), z=h-0.5)
    return s3d.group("underframe", beams, middle, edge, twin, deck)


def central_runner(w=101, d=1198, h=101, board_h=20, block_w=99, block_d=79, pitch=559):
    base = s3d.box("bottom_runner", w=w, d=d, h=board_h)
    blocks = s3d.at(s3d.box("support", w=block_w, d=block_d, h=h-board_h+0.5), on=s3d.grid(nx=1, ny=3, py=pitch), z=board_h-0.5)
    s3d.join(base, blocks)
    s3d.material(base, kind="pine", color="#b69a71")
    return s3d.group("central_runner", base)


def edge_runner(w=101, d=1198, h=101, board_h=20, block_w=99, block_d=79, pitch=559):
    base = s3d.box("bottom_runner", w=w, d=d, h=board_h)
    blocks = s3d.at(s3d.box("support", w=block_w, d=block_d, h=h-board_h+0.5), on=s3d.grid(nx=1, ny=3, py=pitch), z=board_h-0.5)
    s3d.join(base, blocks)
    s3d.material(base, kind="pine", color="#b69a71")
    return s3d.group("edge_runner", base)


def deck_boards(w=100, d=1200, h=20.5, pitch=128.2, count=8):
    boards = s3d.at(s3d.box("deck_board", w=w, d=d, h=h), on=s3d.grid(nx=count, ny=1, px=pitch))
    s3d.material(boards, kind="pine", color="#b69a71")
    return s3d.group("deck_boards", boards)
