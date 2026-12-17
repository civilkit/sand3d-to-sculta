# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(runner_base(), z=0)
    cross = s3d.at(center_crosspiece(), z=136)
    end = s3d.at(end_crosspiece(), x=521, z=136)
    image = s3d.transform(s3d.copy(end), mirror="x")
    top = s3d.at(deck(), y=1, z=171)
    return s3d.assembly("pallet", base, cross, end, image, top)


def runner_base(w=1200, d=192, h=138, runner_t=31, block_w=158, x_pitch=521, y_pitch=404):
    runner = s3d.box("bottom_runner", w=w, d=d, h=runner_t)
    runners = s3d.at(runner, on=s3d.grid(nx=1, ny=3, py=y_pitch))
    block = s3d.box("support_block", w=block_w, d=d, h=h-runner_t+1)
    blocks = s3d.at(block, on=s3d.grid(nx=3, ny=3, px=x_pitch, py=y_pitch), z=runner_t-1)
    body = s3d.join(runners[0], runners[1:], blocks)
    s3d.material(body, "pine", color="#b39365")
    return s3d.group("runner_base", body)


def center_crosspiece(w=158, d=1000, h=36):
    body = s3d.box("crosspiece", w=w, d=d, h=h)
    s3d.material(body, "pine", color="#b39365")
    return s3d.group("center_crosspiece", body)


def end_crosspiece(w=158, d=1000, h=36):
    body = s3d.box("crosspiece", w=w, d=d, h=h)
    s3d.material(body, "pine", color="#b39365")
    return s3d.group("end_crosspiece", body)


def deck(w=1202, outer_d=192, inner_d=130, h=38, outer_pitch=405, inner_pitch=194):
    outer = s3d.box("outer_board", w=w, d=outer_d, h=h)
    outers = s3d.at(outer, on=s3d.grid(nx=1, ny=2, py=outer_pitch*2))
    inner = s3d.box("inner_board", w=w, d=inner_d, h=h)
    inners = s3d.at(inner, on=s3d.grid(nx=1, ny=3, py=inner_pitch))
    for board in outers + inners:
        s3d.material(board, "pine", color="#b39365")
    return s3d.group("deck", outers, inners)
