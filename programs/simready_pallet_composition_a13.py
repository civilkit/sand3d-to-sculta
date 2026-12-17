# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_composition_a13).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_composition_a13" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_composition_a13, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block_stack():
    base = s3d.at(pallet(), y=4)
    blocks = s3d.at(bottom_course(), x=-4, y=3, z=142)
    return s3d.assembly('block_stack', base, blocks)


def pallet(w=1200, d=1000, h=142, rail=100, t=20, foot_w=80, span_x=560, span_y=450):
    lower = s3d.at(s3d.box('bottom_rail', w=w, d=rail, h=t), on=s3d.grid(nx=1, ny=3, py=span_y))
    feet = s3d.at(s3d.box('support', w=foot_w, d=rail, h=h-3*t+2), on=s3d.grid(nx=3, ny=3, px=span_x, py=span_y), z=t-1)
    bearers = s3d.at(s3d.box('bearer', w=foot_w, d=d, h=t+2), on=s3d.grid(nx=3, px=span_x), z=h-2*t-1)
    deck = s3d.at(s3d.box('deck_board', w=w, d=rail, h=t), on=s3d.grid(nx=1, ny=8, py=(d-rail)/7), z=h-t)
    part = s3d.group('pallet', lower, feet, bearers, deck)
    s3d.material(part, kind='pine', color='#a08b69')
    return s3d.group('pallet_group', s3d.at(part, rz=-1.5))


def bottom_course(w=377, d=975, h=304, pitch=400, angle=-1.5):
    solids = s3d.at(s3d.box('lower_block', w=w, d=d, h=h), on=s3d.grid(nx=3, px=pitch), rz=angle)
    s3d.material(solids, kind='concrete', color='#999999')
    middle = s3d.at(middle_course(), x=-4, y=-3, z=300)
    return s3d.group('bottom_course', solids, middle)


def middle_course(w=592, d=315, h=305, rear_w=315, rear_d=592):
    a = s3d.at(s3d.box('front_block', w=w, d=d, h=h), x=-305, y=-305, rz=1.5)
    b = s3d.at(s3d.box('front_block', w=w, d=d, h=h), x=296, y=-333, rz=-0.5)
    c = s3d.at(s3d.box('rear_block', w=rear_w, d=rear_d, h=h), x=-395, y=191, rz=1.2)
    e = s3d.at(s3d.box('rear_block', w=rear_w, d=rear_d, h=h), x=8, y=188, rz=-0.7)
    f = s3d.at(s3d.box('rear_block', w=rear_w, d=rear_d, h=h), x=382, y=183, rz=-6.4)
    s3d.material([a,b,c,e,f], kind='concrete', color='#999999')
    cross = s3d.at(crown_cross_block(), x=135, y=279, z=301)
    front = s3d.at(crown_front_block(), x=235, y=-186, z=301)
    long = s3d.at(crown_long_block(), x=-345, y=67, z=301)
    return s3d.group('middle_course', a,b,c,e,f,cross,front,long)


def crown_cross_block(w=592, d=315, h=302, angle=-1.3):
    solid = s3d.at(s3d.box('cross_block', w=w, d=d, h=h), rz=angle)
    s3d.material(solid, kind='concrete', color='#999999')
    return s3d.group('crown_cross_block', solid)


def crown_front_block(w=592, d=315, h=302, angle=-4.9):
    solid = s3d.at(s3d.box('front_crown', w=w, d=d, h=h), rz=angle)
    s3d.material(solid, kind='concrete', color='#999999')
    return s3d.group('crown_front_block', solid)


def crown_long_block(w=315, d=592, h=302, angle=19.3):
    solid = s3d.at(s3d.box('long_crown', w=w, d=d, h=h), rz=angle)
    s3d.material(solid, kind='concrete', color='#999999')
    return s3d.group('crown_long_block', solid)
