# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(bottom_deck(), z=0)
    middle = s3d.at(center_support(), z=19)
    outer = s3d.at(outer_support(), x=449, z=19)
    twin = s3d.transform(s3d.copy(outer), mirror="x")
    top = s3d.at(top_deck(), z=141)
    return s3d.assembly("pallet", base, middle, outer, twin, top)


def bottom_deck(w=998, d=1200, h=20):
    slab = s3d.box("bottom_slab", w=w, d=d, h=h)
    s3d.material(slab, "plastic", color="#777777")
    return s3d.group("bottom_deck", slab)


def center_support(w=100, d=1198, h=124, rail=22, block_d=102):
    lower = s3d.box("lower_rail", w=w, d=d, h=rail)
    upper = s3d.at(s3d.box("upper_rail", w=w, d=d, h=rail), z=h-rail)
    blocks = s3d.at(s3d.box("spacer", w=w, d=block_d, h=h-rail), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=rail/2)
    solid = s3d.join(lower, upper, blocks)
    s3d.material(solid, "plastic", color="#777777")
    return s3d.group("center_support", solid)


def outer_support(w=100, d=1198, h=124, rail=22, block_d=102):
    lower = s3d.box("lower_rail", w=w, d=d, h=rail)
    upper = s3d.at(s3d.box("upper_rail", w=w, d=d, h=rail), z=h-rail)
    blocks = s3d.at(s3d.box("spacer", w=w, d=block_d, h=h-rail), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=rail/2)
    solid = s3d.join(lower, upper, blocks)
    s3d.material(solid, "plastic", color="#777777")
    return s3d.group("outer_support", solid)


def top_deck(w=998, d=1200, h=20):
    slab = s3d.box("top_slab", w=w, d=d, h=h)
    s3d.material(slab, "plastic", color="#777777")
    return s3d.group("top_deck", slab)
