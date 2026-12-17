# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_suction_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_suction_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_suction_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def probe():
    grip = s3d.at(tapered_grip(), x=-53, y=8, z=0.7)
    peg = s3d.at(end_peg(), x=-116, y=17, z=8)
    shaft = s3d.at(curved_shaft(), x=80.5, y=4.1, z=9.5)
    return s3d.assembly('probe', grip, peg, shaft)


def tapered_grip(length=110, height=24.6, tilt=-10, root_x=-51, root_y=6, axis_z=12.3):
    sections = [(0,4), (2,13), (6,21), (12,height), (20,24), (35,22), (55,18), (75,13), (95,8), (length,4.8)]
    body = s3d.loft('grip', *[s3d.station(z=z, w=d, d=d) for z,d in sections])
    body = s3d.at(body, x=root_x, y=root_y, z=axis_z, ry=90, rz=tilt)
    s3d.material(body, 'rubber', color='#44474a')
    return s3d.group('tapered_grip_group', body)


def end_peg(length=26.2, stem=4.6, swell=10, tilt=-10, axis_z=5):
    body = s3d.loft('peg', *[s3d.station(z=z, w=d, d=d) for z,d in [(0,stem),(5,stem),(8,swell),(13,swell),(17,stem),(length,stem)]])
    body = s3d.at(body, x=-length/2, y=2, z=axis_z, ry=90, rz=tilt)
    s3d.material(body, 'steel', color='#85888a')
    return s3d.group('end_peg_group', body)


def curved_shaft(diameter=4, axis_z=3.5, cx=80.5, cy=4.1, tip_d=7, tip_length=7):
    points = [(2,-5),(35,-11.5),(67,-17),(80,-17),(104,-12),(128,-5),(140,3),(151,15),(159,22)]
    path = s3d.spline([(x-cx,y-cy,axis_z) for x,y in points])
    body = s3d.wire('shaft', path=path, d=diameter)
    tip = s3d.cone('tip_flare', d=diameter, h=tip_length, d2=tip_d)
    tip = s3d.at(tip, x=159-cx, y=22-cy, z=axis_z, ry=90, rz=45)
    body = s3d.join(body, tip)
    s3d.material(body, 'steel', color='#85888a')
    return s3d.group('curved_shaft_group', body)
