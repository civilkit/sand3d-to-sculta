# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_mallet_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_mallet_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_mallet_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mallet():
    grip = s3d.at(handle(), x=10.39, y=0, z=0)
    cross = s3d.at(head(), x=10.39, y=-92.95, z=-0.295)
    return s3d.assembly('mallet', grip, cross)


def handle(center_h=18.28):
    sections = [(-85, 10, 10), (-55, 10, 10), (-30, 17, 17), (-8, 37, 36), (13, 29, 30), (36, 33, 30), (65, 37, 33), (95, 33, 29), (119, 38, 33), (127, 30, 29), (131.7, 1, 1)]
    solid = s3d.loft('grip', *[s3d.station(z=-y, w=w, d=d) for y, w, d in reversed(sections)])
    solid = s3d.at(solid, rx=90, z=center_h)
    s3d.material(solid, 'wood' if False else 'birch', color='#a87943')
    return s3d.group('handle', solid)


def head(w=63.97, d=37.15):
    sections = [(-w/2, d), (-w/2+2, d), (-w/3, d), (-w/6, 32), (0, 30.5), (w/6, 32), (w/3, d), (w/2-2, d), (w/2, d)]
    solid = s3d.loft('head', *[s3d.station(z=x, w=diameter, d=diameter) for x, diameter in sections])
    solid = s3d.at(solid, ry=90, z=d/2)
    s3d.material(solid, 'rubber', color='#292a2c')
    return s3d.group('head', solid)
