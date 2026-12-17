# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_bone_mallet_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_bone_mallet_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_bone_mallet_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mallet():
    h = s3d.at(head(), x=-48.13, y=61.4, z=17.36)
    sh = s3d.at(shaft(), x=-22.6, y=12.5, z=9)
    return s3d.assembly('mallet', h, sh)


def head(length=50.88, radius=17.26, barrel_r=12, barrel_end=31, neck=38):
    outline = s3d.poly([(0,0), s3d.spline([(0,0),(6,1),(10,3),(barrel_r,6),(barrel_r,barrel_end),(8.5,neck),(11,43),(radius,46),(radius,49),(14,length),(0,length)]), (0,0)])
    solid = s3d.revolve('head', outline)
    solid = s3d.at(solid, ry=90)
    s3d.material(solid, 'steel', color='#b0b0b0')
    return s3d.group('head_group', solid)


def shaft(diameter=5, length=76, rise=4.8, drift=2.8, flare=8):
    solid = s3d.wire('shaft', path=[(drift/2,-length/2,2),( -drift/2,length/2,2+rise)], d=diameter)
    collar = s3d.loft('head_flare', s3d.station(z=0,w=diameter,d=diameter), s3d.station(z=5,w=flare,d=flare))
    collar = s3d.at(collar, x=-drift/2, y=length/2-3, z=2+rise, rx=-90)
    solid = s3d.join(solid, collar)
    s3d.material(solid, 'steel', color='#909090')
    grip = s3d.at(paddle_grip(), x=3.1, y=-81.2, z=-9)
    return s3d.group('shaft_group', solid, grip)


def paddle_grip(length=96, width=18.5, thick=12.5, tilt=3.5):
    solid = s3d.loft('grip',
        s3d.station(z=0,w=1,d=1,y=-6,n=2),
        s3d.station(z=4,w=13,d=10,y=-6,n=3),
        s3d.station(z=12,w=width,d=thick,y=-6.5,n=6),
        s3d.station(z=30,w=width,d=thick,y=-7.5,n=7),
        s3d.station(z=55,w=15,d=11,y=-9,n=6),
        s3d.station(z=78,w=10,d=9,y=-10.5,n=5),
        s3d.station(z=89,w=7,d=7,y=-11.5,n=3),
        s3d.station(z=length,w=5,d=5,y=-12,n=2))
    solid = s3d.at(solid, x=1.5, y=-44.5, rx=-90, rz=tilt)
    s3d.material(solid, 'steel', color='#909090')
    return s3d.group('paddle_grip_group', solid)
