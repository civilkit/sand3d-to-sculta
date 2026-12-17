# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-table_packing_heavyduty_c02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "table_packing_heavyduty_c02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/table_packing_heavyduty_c02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def workbench():
    top = s3d.at(tabletop(), x=-23.35, y=26.5, z=946.4)
    frame = s3d.at(upper_frame(), x=-23.35, y=24, z=892)
    return s3d.assembly("workbench", top, frame)


def tabletop(w=761, d=2438, h=46, radius=18):
    solid = s3d.box("top", w=w, d=d, h=h)
    solid = s3d.fillet(solid, r=radius)
    s3d.material(solid, "birch", color="#c3a47b")
    return s3d.group("tabletop", solid)


def upper_frame(w=610, d=2410, h=58, rail=51):
    solid = s3d.at(s3d.box("long_rail", w=rail, d=d, h=h), x=(w-rail)/2)
    twin = s3d.transform(s3d.copy(solid), mirror="x")
    cross = s3d.at(s3d.box("cross_rail", w=w, d=rail, h=h), on=s3d.grid(nx=1, ny=3, py=(d-rail)/2))
    s3d.material(solid, "painted_metal", color="#555b5d")
    s3d.material(twin, "painted_metal", color="#555b5d")
    s3d.material(cross, "painted_metal", color="#555b5d")
    end_upright_placed = s3d.at(end_upright(), x=279.5, y=-1177.5, z=-892)
    end_upright_image = s3d.transform(s3d.copy(end_upright_placed), mirror="x")
    middle_upright_placed = s3d.at(middle_upright(), x=279.5, z=-892)
    middle_upright_image = s3d.transform(s3d.copy(middle_upright_placed), mirror="x")
    far_upright_placed = s3d.at(far_upright(), x=279.5, y=1178.5, z=-892)
    far_upright_image = s3d.transform(s3d.copy(far_upright_placed), mirror="x")
    lower_shelf_placed = s3d.at(lower_shelf(), z=-572)
    middle_crossrail_placed = s3d.at(middle_crossrail(), z=-167)
    return s3d.group("upper_frame", solid, twin, cross, end_upright_placed, end_upright_image, middle_upright_placed, middle_upright_image, far_upright_placed, far_upright_image, lower_shelf_placed, middle_crossrail_placed)


def end_upright(w=94, d=115, h=900, foot=7, lower=45, upper=51, step=350):
    solid = s3d.box("foot", w=w, d=d, h=foot)
    stem = s3d.at(s3d.box("lower_leg", w=lower, d=lower, h=step), z=foot/2)
    sleeve = s3d.at(s3d.box("upper_leg", w=upper, d=upper, h=h-step), z=step)
    solid = s3d.join(solid, stem, sleeve)
    s3d.material(solid, "painted_metal", color="#555b5d")
    return s3d.group("end_upright", solid)


def middle_upright(w=94, d=113, h=900, foot=7, lower=45, upper=51, step=350):
    solid = s3d.box("foot", w=w, d=d, h=foot)
    stem = s3d.at(s3d.box("lower_leg", w=lower, d=lower, h=step), z=foot/2)
    sleeve = s3d.at(s3d.box("upper_leg", w=upper, d=upper, h=h-step), z=step)
    solid = s3d.join(solid, stem, sleeve)
    s3d.material(solid, "painted_metal", color="#555b5d")
    return s3d.group("middle_upright", solid)


def far_upright(w=94, d=115, h=900, foot=7, lower=45, upper=51, step=350):
    solid = s3d.box("foot", w=w, d=d, h=foot)
    stem = s3d.at(s3d.box("lower_leg", w=lower, d=lower, h=step), z=foot/2)
    sleeve = s3d.at(s3d.box("upper_leg", w=upper, d=upper, h=h-step), z=step)
    solid = s3d.join(solid, stem, sleeve)
    s3d.material(solid, "painted_metal", color="#555b5d")
    return s3d.group("far_upright", solid)


def lower_shelf(w=550, d=2390, h=33, sheet=12, rail=18):
    solid = s3d.at(s3d.box("shelf_panel", w=w, d=d, h=sheet), z=h-sheet)
    edge = s3d.at(s3d.box("shelf_rail", w=rail, d=d, h=h), x=(w-rail)/2)
    twin = s3d.transform(s3d.copy(edge), mirror="x")
    solid = s3d.join(solid, edge, twin)
    s3d.material(solid, "painted_metal", color="#777e80")
    return s3d.group("lower_shelf", solid)


def middle_crossrail(w=560, d=51, h=34):
    solid = s3d.box("middle_crossrail", w=w, d=d, h=h)
    s3d.material(solid, "painted_metal", color="#555b5d")
    return s3d.group("middle_crossrail", solid)
