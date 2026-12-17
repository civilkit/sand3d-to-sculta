# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_large_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_large_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_large_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    base = s3d.at(pallet(), z=0)
    body = s3d.at(crate_body(), y=-4, z=140)
    band = s3d.at(longitudinal_band(), x=-296, z=97)
    image = s3d.transform(s3d.copy(band), mirror="x")
    cross = s3d.at(transverse_bands(), y=-14, z=119)
    return s3d.assembly("crate", base, body, band, image, cross)


def pallet(w=1000, d=1200, h=141, runner_w=100, runner_d=1005, board_t=20, block_h=80, block_d=79, runner_pitch=450, bearer_pitch=462, deck_pitch=128.57):
    runners = s3d.at(s3d.box("runners", w=runner_w, d=runner_d, h=board_t), on=s3d.grid(nx=3, px=runner_pitch), y=-3)
    blocks = s3d.at(s3d.box("blocks", w=runner_w, d=block_d, h=block_h+1), on=s3d.grid(nx=3, ny=3, px=runner_pitch, py=bearer_pitch), y=-3, z=board_t-1)
    bearers = s3d.at(s3d.box("bearers", w=w, d=block_d, h=board_t+1), on=s3d.grid(nx=1, ny=3, py=bearer_pitch), y=-3, z=board_t+block_h-1)
    deck = s3d.at(s3d.box("deck", w=runner_w, d=d, h=board_t+1), on=s3d.grid(nx=8, px=deck_pitch), z=h-board_t-1)
    result = s3d.group("pallet", runners, blocks, bearers, deck)
    s3d.material(result, "pine", color="#b09163")
    return result


def crate_body(w=944, d=1024, h=458, ledge_w=1000, ledge_d=1068, ledge_h=102, bottom_drop=10):
    solid = s3d.at(s3d.box("walls", w=w, d=d, h=h+bottom_drop), z=-bottom_drop)
    ledge = s3d.at(s3d.box("lower_ledge", w=ledge_w, d=ledge_d, h=ledge_h+bottom_drop), z=-bottom_drop)
    solid = s3d.join(solid, ledge)
    s3d.material(solid, "pine", color="#b09163")
    cover = s3d.at(lid(), z=437)
    return s3d.group("crate_body", solid, cover)


def lid(w=1000, d=1080, h=102):
    solid = s3d.box("lid", w=w, d=d, h=h)
    s3d.material(solid, "pine", color="#b09163")
    return s3d.group("lid", solid)


def longitudinal_band(w=13, d=1190, h=586, t=6, top_d=1080, foot_d=1035, foot_h=40):
    outline = s3d.poly([(-foot_d/2, 0), (-d/2, foot_h), (-top_d/2, h), (top_d/2, h), (d/2, foot_h), (foot_d/2, 0), (foot_d/2-t, t), (d/2-t, foot_h), (top_d/2-t, h-t), (-top_d/2+t, h-t), (-d/2+t, foot_h), (-foot_d/2+t, t)])
    solid = s3d.at(s3d.extrude("strap", outline, h=w), x=-w/2, rx=90, rz=90)
    s3d.material(solid, "steel", color="#4f5253")
    return s3d.group("longitudinal_band", solid)


def transverse_bands(w=1003, d=633, h=564, t=6, band_w=13, pitch=620):
    outline = s3d.poly([(-w/2, 0), (-w/2, h), (w/2, h), (w/2, 0), (w/2-t, 0), (w/2-t, h-t), (-w/2+t, h-t), (-w/2+t, 0)])
    solid = s3d.at(s3d.extrude("cross_strap", outline, h=band_w), y=band_w/2, rx=90)
    bands = s3d.at(solid, on=s3d.grid(nx=1, ny=2, py=pitch))
    result = s3d.group("transverse_bands", bands)
    s3d.material(result, "steel", color="#4f5253")
    return result
