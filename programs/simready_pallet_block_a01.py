# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(cross_supports(), x=0, y=0, z=19)
    return s3d.assembly("pallet", base)


def cross_supports(w=1000, d=1200, h=82, rail=20):
    beam = s3d.box("cross_rail", w=w, d=rail, h=h)
    beams = s3d.at(beam, on=s3d.grid(nx=1, ny=3, py=(d-rail)/2))
    s3d.material(beams, kind="pine", color="#b69a72")
    bottom = s3d.at(bottom_slats(), x=0, y=0, z=-19)
    deck = s3d.at(deck_slats(), x=0, y=0, z=h-1)
    return s3d.group("cross_supports", beams, bottom, deck)


def bottom_slats(w=1000, d=1200, h=20, slat=100, count=8):
    plank = s3d.box("bottom_plank", w=slat, d=d, h=h)
    planks = s3d.at(plank, on=s3d.grid(nx=count, ny=1, px=(w-slat)/(count-1)))
    s3d.material(planks, kind="pine", color="#b69a72")
    return s3d.group("bottom_slats", planks)


def deck_slats(w=1000, d=1200, h=20, slat=100, count=8):
    plank = s3d.box("deck_plank", w=slat, d=d, h=h)
    planks = s3d.at(plank, on=s3d.grid(nx=count, ny=1, px=(w-slat)/(count-1)))
    s3d.material(planks, kind="pine", color="#b69a72")
    return s3d.group("deck_slats", planks)
