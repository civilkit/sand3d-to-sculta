# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(center_runner(), y=1)
    side = s3d.at(outer_runner(), x=437.5, y=1)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    top = s3d.at(deck(), y=1, z=138.5)
    return s3d.assembly("pallet", base, side, twin, top)


def center_runner(w=139, d=1222, h=140, t=17, block_d=185, middle_d=95, middle_y=18, tie_w=1014, tie_d=139):
    bottom = s3d.box("bottom_runner", w=w, d=d, h=t)
    upper = s3d.at(s3d.box("upper_bearer", w=w, d=d, h=h-122), z=122)
    ends = s3d.at(s3d.box("end_block", w=w, d=block_d, h=h-t*2), on=s3d.grid(nx=1, ny=2, py=d-block_d), z=t-0.5)
    mid = s3d.at(s3d.box("middle_block", w=w, d=middle_d, h=h-t*2), y=middle_y, z=t-0.5)
    ties = s3d.at(s3d.box("bottom_tie", w=tie_w, d=tie_d, h=t), on=s3d.grid(nx=1, ny=2, py=d-tie_d))
    solid = s3d.join(bottom, upper, ends, mid, ties)
    s3d.material(solid, "pine", color="#b49a72")
    return s3d.group("center_runner", solid)


def outer_runner(w=139, d=1222, h=140, t=17, block_d=185, middle_d=95, middle_y=18):
    bottom = s3d.box("bottom_runner", w=w, d=d, h=t)
    upper = s3d.at(s3d.box("upper_bearer", w=w, d=d, h=h-122), z=122)
    ends = s3d.at(s3d.box("end_block", w=w, d=block_d, h=h-t*2), on=s3d.grid(nx=1, ny=2, py=d-block_d), z=t-0.5)
    mid = s3d.at(s3d.box("middle_block", w=w, d=middle_d, h=h-t*2), y=middle_y, z=t-0.5)
    solid = s3d.join(bottom, upper, ends, mid)
    s3d.material(solid, "pine", color="#b49a72")
    return s3d.group("outer_runner", solid)


def deck(w=1015, d=1222, h=18.6, broad=139, narrow=89, pitch=125, end_gap=9):
    boards = s3d.at(s3d.box("deck_plank", w=w, d=narrow, h=h), on=s3d.grid(nx=1, ny=5, py=pitch))
    end_boards = []
    for y in (-d/2+broad/2, -d/2+broad*1.5+end_gap, d/2-broad*1.5-end_gap, d/2-broad/2):
        end_boards.append(s3d.at(s3d.box("broad_plank", w=w, d=broad, h=h), y=y))
    for ob in [boards, *end_boards]:
        s3d.material(ob, "pine", color="#b49a72")
    return s3d.group("deck", boards, end_boards)
