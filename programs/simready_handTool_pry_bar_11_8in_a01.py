# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_pry_bar_11_8in_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_pry_bar_11_8in_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_pry_bar_11_8in_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def prybar():
    handle_placed = s3d.at(handle(), x=65.66, y=76.6, z=3.79)
    collar_placed = s3d.at(collar(), x=65.66, y=28.2, z=0.2)
    return s3d.assembly('prybar', handle_placed, collar_placed)


def handle(w=28, d=82.44, h=29, neck=26, end=9, transition=15, cap=7):
    middle = s3d.extrude('grip_middle', s3d.superellipse(w=w, d=w, n=2.9), h=d-transition-cap)
    middle = s3d.at(middle, rx=-90, y=-d/2+transition, z=h/2)
    front = s3d.loft('grip_neck',
        s3d.station(z=0, w=neck, d=neck),
        s3d.station(z=transition/2, w=w, d=w),
        s3d.station(z=transition, w=w, d=w, n=2.9))
    front = s3d.at(front, rx=-90, y=-d/2, z=h/2)
    back = s3d.loft('grip_butt',
        s3d.station(z=-1, w=w, d=w, n=2.9),
        s3d.station(z=0, w=w, d=w, n=2.9),
        s3d.station(z=2, w=w, d=w),
        s3d.station(z=cap-2, w=20, d=20),
        s3d.station(z=cap, w=end, d=end))
    back = s3d.at(back, rx=-90, y=d/2-cap, z=h/2)
    front = s3d.transform(front, y=0.1)
    solid = s3d.join(middle, front, back)
    s3d.material(solid, 'rubber', color='#292b2d')
    return s3d.group('handle_group', solid)


def collar(w=36.18, d=24, h=36.18, nose=26, neck=26):
    solid = s3d.loft('guard',
        s3d.station(z=1, w=nose, d=nose),
        s3d.station(z=4, w=28, d=28),
        s3d.station(z=11, w=34, d=34),
        s3d.station(z=13, w=w, d=w),
        s3d.station(z=15, w=w, d=w),
        s3d.station(z=17, w=29, d=29),
        s3d.station(z=d-2, w=neck, d=neck),
        s3d.station(z=d, w=neck, d=neck))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, 'plastic', color='#303235')
    shaft_placed = s3d.at(shaft(), y=-96.6, z=14.6)
    return s3d.group('collar_group', solid, shaft_placed)


def shaft(w=10, d=174, h=8):
    solid = s3d.box('shaft', w=w, d=d, h=h)
    s3d.material(solid, 'steel', color='#888b8e')
    blade_placed = s3d.at(blade(), y=-106, z=1.2)
    return s3d.group('shaft_group', solid, blade_placed)


def blade(w=21, d=39.84, h=15):
    solid = s3d.loft('blade',
        s3d.station(z=0, w=10, d=8, y=2, n=10),
        s3d.station(z=12, w=16, d=6, y=6, n=10),
        s3d.station(z=21, w=w, d=5, y=8, n=10),
        s3d.station(z=d-2, w=13, d=2, y=h-1, n=10),
        s3d.station(z=d, w=11, d=1, y=h, n=10))
    solid = s3d.at(solid, rx=90, y=d/2)
    s3d.material(solid, 'steel', color='#888b8e')
    return s3d.group('blade_group', solid)
