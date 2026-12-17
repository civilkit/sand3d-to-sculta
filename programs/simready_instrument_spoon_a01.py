# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_spoon_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_spoon_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_spoon_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def curette():
    handle_placed = s3d.at(handle(), x=-34.43, y=1.5, z=-14.4)
    shaft_placed = s3d.at(shaft(), x=-34.43, y=-85, z=-3.5)
    return s3d.assembly("curette", handle_placed, shaft_placed)


def handle(w=28.9, d=129, h=28.8):
    outline = s3d.poly([(0, 0), (3.5, 0), s3d.spline([(3.5, 0), (6, 5), (6, 14), (10, 27), (10.5, 44), (13.5, 62), (w/2, 79), (14, 90), (13, 109), (11, 121), (8, 126), (3, d), (0, d)]), (0, 0)])
    solid = s3d.at(s3d.revolve("handle", outline), y=-d/2, z=h/2, rx=-90)
    s3d.material(solid, "plastic", color="#45474b")
    return s3d.group("handle_group", solid)


def shaft(w=7, d=46, h=7):
    solid = s3d.at(s3d.cone("shaft", d=2.8, d2=w, h=d), y=-d/2, z=h/2, rx=-90)
    s3d.material(solid, "steel", color="#a8a9ab")
    cup_placed = s3d.at(cup(), y=-25.75, z=2.3)
    return s3d.group("shaft_group", solid, cup_placed)


def cup(w=10.5, d=11, h=4.5, t=1):
    profile = s3d.poly([(0, 0), s3d.spline([(0, 0), (w/3, h/5), (w/2, h)]), (w/2-t, h), s3d.spline([(w/2-t, h), (w/3-t/2, h/5+t), (0, t)]), (0, 0)])
    solid = s3d.revolve("cup", profile)
    s3d.material(solid, "steel", color="#a8a9ab")
    return s3d.group("cup_group", solid)
