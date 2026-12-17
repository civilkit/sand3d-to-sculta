# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_large_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_large_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_large_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_crate():
    base = s3d.at(pallet(), z=0)
    crate = s3d.at(crate_body(), y=8, z=138)
    band = s3d.at(lengthwise_band(), x=296, z=98.1)
    image = s3d.transform(s3d.copy(band), mirror="x")
    cross = s3d.at(crosswise_bands(), y=19.5, z=98.1)
    return s3d.assembly("pallet_crate", base, crate, band, image, cross)


def pallet(w=1000, d=1200, h=140, runner_w=100, block_d=80, bottom_t=20, bearer_t=20, deck_t=20):
    runners = s3d.at(s3d.box("runners", w=runner_w, d=d, h=bottom_t), on=s3d.grid(nx=3, px=(w-runner_w)/2))
    blocks = s3d.at(s3d.box("blocks", w=runner_w, d=block_d, h=h-bottom_t-bearer_t-deck_t+2), on=s3d.grid(nx=3, ny=3, px=(w-runner_w)/2, py=(d-block_d)/2), z=bottom_t-1)
    bearers = s3d.at(s3d.box("bearers", w=w, d=block_d, h=bearer_t+2), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=h-deck_t-bearer_t-1)
    deck = s3d.at(s3d.box("deck", w=w, d=d, h=deck_t+1), z=h-deck_t-1)
    solid = s3d.join(deck, runners, blocks, bearers)
    s3d.material(solid, kind="pine", color="#a68b64")
    return s3d.group("pallet", solid)


def crate_body(w=976, d=1036, h=470, trim_h=80, trim_t=12):
    solid = s3d.box("walls", w=w, d=d, h=h)
    trim = s3d.box("bottom_edging", w=w+2*trim_t, d=d+2*trim_t, h=trim_h)
    solid = s3d.join(solid, trim)
    s3d.material(solid, kind="pine", color="#b69a71")
    lid_placed = s3d.at(lid(), z=466)
    return s3d.group("crate_body", solid, lid_placed)


def lid(w=1000, d=1070, h=72):
    solid = s3d.box("lid", w=w, d=d, h=h)
    s3d.material(solid, kind="pine", color="#b69a71")
    return s3d.group("lid", solid)


def lengthwise_band(w=13, d=1202, h=579.9, t=6.1, top_d=1074):
    outline = s3d.poly([(-d/2,0), (d/2,0), (top_d/2,h), (-top_d/2,h)])
    inner = s3d.poly([(-d/2+t,t), (d/2-t,t), (top_d/2-t,h-t), (-top_d/2+t,h-t)])
    solid = s3d.extrude("strap", outline, h=w)
    tool = s3d.extrude("inside", inner, h=w+2)
    solid = s3d.cut(solid, s3d.at(tool, z=-1))
    solid = s3d.at(solid, rx=90, rz=90, x=-w/2)
    s3d.material(solid, kind="steel", color="#444746")
    return s3d.group("lengthwise_band", solid)


def crosswise_bands(w=1014, d=684, h=579.9, strap_w=13, t=5.1):
    outline = s3d.rect(w=w, d=h)
    inner = s3d.rect(w=w-2*t, d=h-2*t)
    solid = s3d.extrude("strap", outline, h=strap_w)
    tool = s3d.extrude("inside", inner, h=strap_w+2)
    solid = s3d.cut(solid, s3d.at(tool, z=-1))
    solid = s3d.at(solid, rx=90, y=strap_w/2, z=h/2)
    straps = s3d.at(solid, on=s3d.grid(nx=1, ny=2, py=d-strap_w))
    s3d.material(straps, kind="steel", color="#444746")
    return s3d.group("crosswise_bands", straps)
