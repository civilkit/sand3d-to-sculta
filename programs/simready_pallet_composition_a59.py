# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_composition_a59).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_composition_a59" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_composition_a59, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_load():
    base = s3d.at(pallet(), x=0, y=0, z=0)
    tall = s3d.at(tall_upright(), x=172, y=-126, z=140, rz=-5.5)
    inner = s3d.at(inner_upright(), x=172, y=311, z=140, rz=2.2)
    broad = s3d.at(broad_edge_box(), x=-248, y=278, z=140)
    small = s3d.at(small_edge_box(), x=-203, y=-311, z=141)
    top = s3d.at(top_box(), x=140, y=200, z=558)
    return s3d.assembly('pallet_load', base, tall, inner, broad, small, top)


def pallet(w=798, d=1200, h=141, board=100, t=20, block_d=80):
    runners = s3d.at(s3d.box('runners', w=board, d=d, h=t), on=s3d.grid(nx=3, px=(w-board)/2))
    blocks = s3d.at(s3d.box('blocks', w=board, d=block_d, h=h-3*t+2), on=s3d.grid(nx=3, ny=3, px=(w-board)/2, py=(d-block_d)/2), z=t-1)
    bearers = s3d.at(s3d.box('bearers', w=w, d=block_d, h=t+1), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=h-2*t)
    deck = s3d.at(s3d.box('deck', w=board, d=d, h=t+1), on=s3d.grid(nx=5, px=(w-board)/4), z=h-t)
    solid = s3d.join(runners[0], runners[1:], blocks, bearers, deck)
    s3d.material(solid, 'pine', color='#b08c5a')
    return s3d.group('pallet_group', solid)


def tall_upright(w=410, d=410, h=418):
    solid = s3d.box('tall_upright', w=w, d=d, h=h)
    s3d.material(solid, 'plastic', color='#af9068', roughness=0.9)
    return s3d.group('tall_upright_group', solid)


def inner_upright(w=410, d=410, h=418):
    solid = s3d.box('inner_upright', w=w, d=d, h=h)
    s3d.material(solid, 'plastic', color='#b69a73', roughness=0.9)
    return s3d.group('inner_upright_group', solid)


def broad_edge_box(w=361, d=609, h=164):
    solid = s3d.box('broad_edge_box', w=w, d=d, h=h)
    s3d.material(solid, 'plastic', color='#a98a60', roughness=0.9)
    middle = s3d.at(middle_box(), x=21, y=-58, z=163)
    return s3d.group('broad_edge_box_group', solid, middle)


def middle_box(w=362, d=609, h=162):
    solid = s3d.box('middle_box', w=w, d=d, h=h)
    s3d.material(solid, 'plastic', color='#b8996d', roughness=0.9)
    return s3d.group('middle_box_group', solid)


def small_edge_box(w=281, d=437, h=156):
    solid = s3d.box('small_edge_box', w=w, d=d, h=h)
    s3d.material(solid, 'plastic', color='#b59770', roughness=0.9)
    return s3d.group('small_edge_box_group', solid)


def top_box(w=509, d=610, h=164.9, overlap=2):
    solid = s3d.at(s3d.box('top_box', w=w, d=d, h=h+overlap), z=-overlap)
    s3d.material(solid, 'plastic', color='#bd9e73', roughness=0.9)
    return s3d.group('top_box_group', solid)
