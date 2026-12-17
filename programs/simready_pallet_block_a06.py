# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_block_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_block_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_block_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    deck_placed = s3d.at(deck(), z=120)
    cross_bearers_placed = s3d.at(cross_bearers(), z=99.8)
    outer_runner_placed = s3d.at(outer_runner(), x=449)
    outer_runner_image = s3d.transform(s3d.copy(outer_runner_placed), mirror="x")
    middle_runner_placed = s3d.at(middle_runner(), z=0)
    return s3d.assembly("pallet", deck_placed, cross_bearers_placed, outer_runner_placed, outer_runner_image, middle_runner_placed)


def deck(w=999.1, d=1200, h=20.2):
    slab = s3d.box("deck", w=w, d=d, h=h)
    s3d.material(slab, kind="pine", color="#b99a70")
    return s3d.group("deck", slab)


def cross_bearers(w=998, d=1198, h=20.4, bearer_d=80):
    beams = s3d.at(s3d.box("bearer", w=w, d=bearer_d, h=h), on=s3d.grid(nx=1, ny=3, py=(d-bearer_d)/2))
    for beam in beams:
        s3d.material(beam, kind="pine", color="#b99a70")
    return s3d.group("cross_bearers", beams)


def outer_runner(w=100, d=1196, h=100.4, strip_h=20, block_d=79):
    strip = s3d.box("bottom_strip", w=w, d=d, h=strip_h)
    blocks = s3d.at(s3d.box("support_block", w=w, d=block_d, h=h-strip_h+1), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=strip_h-1)
    runner = s3d.join(strip, blocks)
    s3d.material(runner, kind="pine", color="#b99a70")
    return s3d.group("outer_runner", runner)


def middle_runner(w=100, d=1196, h=100.4, strip_h=20, block_d=79):
    strip = s3d.box("bottom_strip", w=w, d=d, h=strip_h)
    blocks = s3d.at(s3d.box("support_block", w=w, d=block_d, h=h-strip_h+1), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=strip_h-1)
    runner = s3d.join(strip, blocks)
    s3d.material(runner, kind="pine", color="#b99a70")
    return s3d.group("middle_runner", runner)
