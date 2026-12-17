# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    top = s3d.at(deck(), z=171)
    strip = s3d.at(cross_strip(), x=522, z=136)
    image = s3d.transform(s3d.copy(strip), mirror="x")
    middle = s3d.at(middle_strip(), z=136)
    return s3d.assembly("pallet", top, strip, image, middle)


def deck(w=1204, d=1002, h=38, outer=192, inner=130, pitch=193):
    boards = []
    for y in (-d/2+outer/2, d/2-outer/2):
        board = s3d.at(s3d.box("edge_board", w=w, d=outer, h=h), y=y)
        s3d.material(board, "pine", color="#b99970")
        boards.append(board)
    for y in (-pitch, 0, pitch):
        board = s3d.at(s3d.box("deck_board", w=w, d=inner, h=h), y=y)
        s3d.material(board, "pine", color="#b99970")
        boards.append(board)
    return s3d.group("deck", *boards)


def cross_strip(w=158, d=1002, h=37):
    solid = s3d.box("cross_strip", w=w, d=d, h=h)
    s3d.material(solid, "pine", color="#b99970")
    outer = s3d.at(outer_runner(), x=-522, y=403, z=-136)
    opposite = s3d.at(opposite_runner(), x=-522, y=-405, z=-136)
    return s3d.group("cross_strip", solid, outer, opposite)


def outer_runner(w=1200, d=192, h=138, rail=31, block=158, pitch=522, overlap=1):
    base = s3d.at(s3d.box("bottom_rail", w=w/2+overlap, d=d, h=rail), x=-w/4+overlap/2)
    end = s3d.at(s3d.box("end_block", w=block, d=d, h=h-rail+overlap), x=-pitch, z=rail-overlap)
    center = s3d.at(s3d.box("center_block", w=block/2+overlap, d=d, h=h-rail+overlap), x=-block/4+overlap/2, z=rail-overlap)
    solid = s3d.join(base, end, center)
    s3d.material(solid, "pine", color="#b99970")
    return s3d.group("outer_runner", solid)


def opposite_runner(w=1200, d=192, h=138, rail=31, block=160, pitch=521, overlap=1):
    base = s3d.at(s3d.box("bottom_rail", w=w/2+overlap, d=d, h=rail), x=-w/4+overlap/2)
    end = s3d.at(s3d.box("end_block", w=block, d=d, h=h-rail+overlap), x=-pitch, z=rail-overlap)
    center = s3d.at(s3d.box("center_block", w=block/2+overlap, d=d, h=h-rail+overlap), x=-block/4+overlap/2, z=rail-overlap)
    solid = s3d.join(base, end, center)
    s3d.material(solid, "pine", color="#b99970")
    return s3d.group("opposite_runner", solid)


def middle_strip(w=158, d=1002, h=37):
    solid = s3d.box("middle_strip", w=w, d=d, h=h)
    s3d.material(solid, "pine", color="#b99970")
    runner = s3d.at(middle_runner(), z=-136)
    return s3d.group("middle_strip", solid, runner)


def middle_runner(w=1200, d=190, h=138, rail=31, block=158, pitch=522, overlap=1):
    base = s3d.box("bottom_rail", w=w, d=d, h=rail)
    blocks = s3d.at(s3d.box("support_block", w=block, d=d, h=h-rail+overlap), on=s3d.grid(nx=3, px=pitch), z=rail-overlap)
    solid = s3d.join(base, blocks)
    s3d.material(solid, "pine", color="#b99970")
    return s3d.group("middle_runner", solid)
