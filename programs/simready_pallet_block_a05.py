# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    base = s3d.at(lower_rails(), y=1)
    supports = s3d.at(cross_supports(), y=-1, z=19)
    return s3d.assembly("pallet", base, supports)


def lower_rails(w=100, d=1042, h=20, pitch=147.5, count=7):
    rail = s3d.box("lower_rail", w=w, d=d, h=h)
    s3d.material(rail, "pine", color="#b79362")
    rails = s3d.at(rail, on=s3d.grid(nx=count, px=pitch))
    return s3d.group("lower_rails", rails)


def cross_supports(w=1000, d=40, h=101, pitch=470, count=3):
    beam = s3d.box("cross_beam", w=w, d=d, h=h)
    s3d.material(beam, "pine", color="#b79362")
    beams = s3d.at(beam, on=s3d.grid(nx=1, ny=count, py=pitch))
    deck = s3d.at(deck_slats(), y=1, z=100)
    return s3d.group("cross_supports", beams, deck)


def deck_slats(w=100, d=1200, h=20, pitch=128.57, count=8):
    slat = s3d.box("deck_slat", w=w, d=d, h=h)
    s3d.material(slat, "pine", color="#b79362")
    slats = s3d.at(slat, on=s3d.grid(nx=count, px=pitch))
    return s3d.group("deck_slats", slats)
