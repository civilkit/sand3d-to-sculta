# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_crate():
    base = s3d.at(support(), x=0, y=0, z=0)
    body = s3d.at(crate_body(), y=9, z=118)
    return s3d.assembly('pallet_crate', base, body)


def support(w=900, d=900, h=120, board=21, runner=32, pitch=432, bottom_pitch=396, deck_pitch=196, deck_width=110):
    bottom = s3d.at(s3d.box('bottom_boards', w=w, d=deck_width, h=board), on=s3d.grid(nx=1, ny=3, py=bottom_pitch))
    rails = s3d.at(s3d.box('runners', w=runner, d=d, h=h-2*board+2), on=s3d.grid(nx=3, ny=1, px=pitch), z=board-1)
    deck = s3d.at(s3d.box('deck_boards', w=w, d=deck_width, h=board), on=s3d.grid(nx=1, ny=5, py=deck_pitch), z=h-board)
    solid = s3d.join(bottom[0], bottom[1:], rails, deck)
    s3d.material(solid, 'pine', color='#89765b')
    return s3d.group('support', solid)


def crate_body(w=915, d=921, h=906, cover_z=743, slot_x=51, slot_y=260, slot_w=20, slot_d=420, slot_z=180, corner_x=258, corner_y=318, corner_w=405, corner_d=291, corner_z=412):
    solid = s3d.box('enclosure', w=w, d=d, h=h)
    slot = s3d.at(s3d.box('vertical_recess', w=slot_w, d=slot_d, h=cover_z-slot_z+1), x=slot_x, y=slot_y, z=slot_z)
    corner = s3d.at(s3d.box('corner_recess', w=corner_w+slot_w, d=corner_d+slot_w, h=h), x=corner_x, y=corner_y, z=corner_z)
    solid = s3d.cut(solid, slot, corner)
    s3d.material(solid, 'plastic', color='#777a76')
    cover = s3d.at(top_cover(), x=0.5, z=cover_z)
    panel = s3d.at(projecting_panel(), x=corner_x, y=corner_y, z=corner_z)
    return s3d.group('crate_body', solid, cover, panel)


def top_cover(w=921, d=928.2, h=176, main_w=608, main_d=612, strip_w=306, rear_w=503, rear_d=294, step=13):
    main = s3d.at(s3d.box('main_lid', w=main_w, d=main_d, h=h), x=(main_w-w)/2, y=(main_d-d)/2)
    strip = s3d.at(s3d.box('raised_strip', w=strip_w, d=main_d, h=h-step/2), x=(w-strip_w)/2, y=(main_d-d)/2)
    rear = s3d.at(s3d.box('rear_lid', w=rear_w, d=rear_d, h=h-step), x=(rear_w-w)/2, y=(d-rear_d)/2)
    solid = s3d.join(main, strip, rear)
    s3d.material(solid, 'plastic', color='#777a76')
    return s3d.group('top_cover', solid)


def projecting_panel(w=405, d=291, h=515, inset=76, cap=184, tongue_w=63, tongue_d=155):
    panel = s3d.at(s3d.box('projecting_face', w=w-inset, d=d, h=h), x=inset/2)
    cap_solid = s3d.at(s3d.box('overlapping_block', w=w, d=d, h=cap), z=h-cap)
    tongue = s3d.at(s3d.box('recess_tab', w=tongue_w, d=tongue_d, h=h-cap+1), x=-(w-tongue_w)/2, y=(d-tongue_d)/2)
    solid = s3d.join(panel, cap_solid, tongue)
    s3d.material(solid, 'plastic', color='#777a76')
    return s3d.group('projecting_panel', solid)
