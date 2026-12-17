# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-table_metal_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "table_metal_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/table_metal_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def workstation():
    top = s3d.at(worktop(), x=-64, y=78, z=776)
    frame = s3d.at(end_frame(), x=887, y=78, z=0)
    twin = s3d.transform(s3d.copy(frame), mirror="x", x=-128)
    low = s3d.at(lower_shelf(), x=-64, y=78, z=253)
    post = s3d.at(tall_upright(), x=887, y=65, z=860)
    post_image = s3d.transform(s3d.copy(post), mirror="x", x=-128)
    mid = s3d.at(middle_shelf(), x=-64, y=-79, z=1362)
    upper = s3d.at(upper_shelf(), x=-64, y=-79, z=1767)
    rails = s3d.at(cross_rails(), x=-64, y=-251, z=964)
    return s3d.assembly("workstation", top, frame, twin, low, post, post_image, mid, upper, rails)


def worktop(w=2072, d=867, h=92, skin=35, rail=3, inset=62):
    slab = s3d.at(s3d.box("work_surface", w=w, d=d, h=skin), z=h-skin)
    apron = s3d.at(s3d.box("apron", w=w-inset, d=rail, h=h-skin+rail), y=d/2-inset)
    back = s3d.at(s3d.copy(apron), y=-d/2+inset)
    s3d.material(slab, "painted_metal", color="#898b8a")
    s3d.material(apron, "painted_metal", color="#777a78")
    s3d.material(back, "painted_metal", color="#777a78")
    return s3d.group("worktop", slab, apron, back)


def end_frame(w=106, d=824, h=831, post=52, foot=4, pitch=716, beam=50):
    legs = s3d.at(s3d.box("leg", w=post, d=post, h=h-foot), on=s3d.grid(nx=1, ny=2, py=pitch), z=foot)
    feet = s3d.at(s3d.box("foot", w=w, d=w, h=foot), on=s3d.grid(nx=1, ny=2, py=pitch))
    cross = s3d.at(s3d.box("end_rail", w=post, d=pitch+post, h=beam), z=h-beam)
    for ob in [legs, feet, cross]:
        s3d.material(ob, "painted_metal", color="#777a78")
    return s3d.group("end_frame", legs, feet, cross)


def lower_shelf(w=1965, d=664, h=446, t=3, lip=27, divider=22, divider_d=589, pitch=373):
    pan = s3d.at(s3d.box("bottom_shelf", w=w, d=d, h=t), z=lip-t)
    edges = s3d.at(s3d.box("shelf_edge", w=w, d=t, h=lip), on=s3d.grid(nx=1, ny=2, py=d-t))
    plates = s3d.at(s3d.box("lower_divider", w=divider, d=divider_d, h=h-lip), on=s3d.grid(nx=4, px=pitch), z=lip-t)
    rails = s3d.at(s3d.box("upper_rail", w=w, d=t, h=lip), on=s3d.grid(nx=1, ny=2, py=d-t), z=h-lip)
    ceiling = s3d.at(s3d.box("cubby_ceiling", w=w, d=d, h=t), z=h-t)
    for ob in [pan, edges, plates, rails, ceiling]:
        s3d.material(ob, "painted_metal", color="#898b8a")
    return s3d.group("lower_shelf", pan, edges, plates, rails, ceiling)


def tall_upright(w=48, d=770, h=1618, post_h=1490, rear=-351, arm_w=40, arm_h=57, bend=480, drop=130):
    post = s3d.at(s3d.box("upright", w=w, d=w, h=post_h), y=rear)
    profile = s3d.poly([(rear, post_h-arm_h), (rear+bend, h-arm_h), (rear+d, h-drop-arm_h), (rear+d, h-drop), (rear+bend, h), (rear, post_h)])
    arm = s3d.at(s3d.extrude("overhead_arm", profile, h=arm_w), x=-arm_w/2, rx=90, rz=90)
    s3d.material(post, "painted_metal", color="#777a78")
    s3d.material(arm, "painted_metal", color="#898b8a")
    return s3d.group("tall_upright", post, arm)


def middle_shelf(w=1961, d=354, t=3, lip=36, rear_lip=33):
    pan = s3d.at(s3d.box("middle_pan", w=w, d=d, h=t), z=lip-t)
    front = s3d.at(s3d.box("folded_edge", w=w, d=t, h=lip), y=(d-t)/2)
    back = s3d.at(s3d.box("rear_upstand", w=w, d=t, h=rear_lip+t), y=-(d-t)/2, z=lip-t)
    for ob in [pan, front, back]:
        s3d.material(ob, "painted_metal", color="#898b8a")
    return s3d.group("middle_shelf", pan, front, back)


def upper_shelf(w=1963, d=354, h=409, t=3, lip=36, plate_t=8, pitch=389.5, plate_d=354, radius=24):
    pan = s3d.at(s3d.box("upper_pan", w=w, d=d, h=t), z=lip-t)
    edges = s3d.at(s3d.box("upper_edge", w=w, d=t, h=lip), on=s3d.grid(nx=1, ny=2, py=d-t))
    profile = s3d.rect(w=plate_d, d=h-lip, r=radius)
    divider = s3d.extrude("top_divider", profile, h=plate_t)
    divider = s3d.at(divider, rx=90, rz=90, x=-plate_t/2, z=lip+(h-lip)/2)
    plates = s3d.at(divider, on=s3d.grid(nx=6, px=pitch))
    for ob in [pan, edges, plates]:
        s3d.material(ob, "painted_metal", color="#898b8a")
    return s3d.group("upper_shelf", pan, edges, plates)


def cross_rails(w=1905, d=80, h=87, t=3, rod=19, y_offset=91, level=337, first=254):
    rail = s3d.box("back_channel", w=w, d=d, h=t)
    sides = s3d.at(s3d.box("channel_side", w=w, d=t, h=h), on=s3d.grid(nx=1, ny=2, py=d-t))
    rod_a = s3d.at(s3d.cylinder("round_rail", d=rod, h=w), x=-w/2, y=y_offset, z=first, ry=90)
    rod_b = s3d.at(s3d.copy(rod_a), z=first+level)
    for ob in [rail, sides, rod_a, rod_b]:
        s3d.material(ob, "painted_metal", color="#777a78")
    return s3d.group("cross_rails", rail, sides, rod_a, rod_b)
