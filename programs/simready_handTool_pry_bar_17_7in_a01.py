# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_pry_bar_17_7in_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_pry_bar_17_7in_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_pry_bar_17_7in_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pry_tool():
    grip_placed = s3d.at(grip(), x=113.4, y=125.5, z=4.7)
    collar_placed = s3d.at(collar(), x=113.4, y=65, z=0.3)
    return s3d.assembly('pry_tool', grip_placed, collar_placed)


def grip(w=36, d=107, h=37, neck=33, rear=12):
    solid = s3d.loft('grip', s3d.station(z=0, w=neck, d=neck), s3d.station(z=10, w=neck, d=neck), s3d.station(z=18, w=w, d=w, n=2.9), s3d.station(z=40, w=w, d=w, n=2.9), s3d.station(z=60, w=w, d=w, n=2.9), s3d.station(z=80, w=w, d=w, n=2.9), s3d.station(z=94, w=w, d=w, n=2.9), s3d.station(z=98, w=w, d=w, n=2.9), s3d.station(z=102, w=30, d=30, n=2.5), s3d.station(z=d, w=rear, d=rear))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, 'plastic', color='#302e29')
    return s3d.group('grip_group', solid)


def collar(w=45.72, d=23, h=45.72):
    solid = s3d.loft('collar', s3d.station(z=0, w=35, d=35), s3d.station(z=5, w=39, d=39), s3d.station(z=12, w=w, d=w), s3d.station(z=15, w=w, d=w), s3d.station(z=19, w=38, d=38), s3d.station(z=d, w=33, d=33))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, 'rubber', color='#262626')
    shaft_placed = s3d.at(shaft(), y=-154.5, z=16.9)
    return s3d.group('collar_group', solid, shaft_placed)


def shaft(w=13, d=291, h=12):
    solid = s3d.box('shaft', w=w, d=d, h=h)
    s3d.material(solid, 'steel', color='#878b8e')
    blade_placed = s3d.at(blade(), y=-168.5, z=2.5)
    return s3d.group('shaft_group', solid, blade_placed)


def blade(w=28, d=61, h=22, tip=15, t=2):
    solid = s3d.loft('blade', s3d.station(z=0, w=13, d=12, y=3.5, n=8), s3d.station(z=7, w=17, d=11, y=4.5, n=6), s3d.station(z=22, w=26, d=8, y=9, n=8), s3d.station(z=30, w=w, d=6, y=11, n=8), s3d.station(z=d, w=tip, d=t, y=h-t/2, n=8))
    solid = s3d.at(solid, rx=90, y=36, z=0)
    s3d.material(solid, 'steel', color='#878b8e')
    return s3d.group('blade_group', solid)
