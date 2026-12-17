# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_hammer_crossPeen_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_hammer_crossPeen_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_hammer_crossPeen_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def hammer():
    head = s3d.at(hammer_head(), x=-62.74, y=-81.2, z=0.1)
    grip = s3d.at(handle(), x=-62.74, y=52.3, z=3.3)
    return s3d.assembly("hammer", head, grip)


def hammer_head(w=104.4, d=36, h=35.9, bevel=4, waist=44):
    solid = s3d.loft("head", s3d.station(z=0, w=d, d=h, n=3), s3d.station(z=bevel, w=d, d=h, n=3.5), s3d.station(z=w/4, w=d, d=h, n=3.5), s3d.station(z=w/3, w=d, d=h, n=6), s3d.station(z=w/2, w=waist, d=h, x=(waist-d)/2, n=4), s3d.station(z=w*2/3, w=d, d=h, n=6), s3d.station(z=w*3/4, w=d, d=h, n=3.5), s3d.station(z=w-bevel, w=d, d=h, n=3.5), s3d.station(z=w, w=d, d=h, n=3))
    solid = s3d.at(solid, rx=90, rz=90, x=-w/2, z=h/2)
    s3d.material(solid, "steel", color="#55595c", roughness=0.65)
    return s3d.group("hammer_head_group", solid)


def handle(w=35, d=231.9, h=29, neck=27, grip=30, end=33):
    solid = s3d.loft("handle", s3d.station(z=0, w=w, d=h, n=2.3), s3d.station(z=30, w=29, d=28, n=2.3), s3d.station(z=65, w=neck, d=28, n=2.4), s3d.station(z=95, w=28, d=28, n=2.5), s3d.station(z=125, w=grip, d=h, n=2.5), s3d.station(z=165, w=grip, d=28, n=2.6), s3d.station(z=190, w=28, d=28, n=2.6), s3d.station(z=210, w=grip, d=28, n=2.6), s3d.station(z=d-3, w=w, d=28, n=2.6), s3d.station(z=d, w=end, d=25, n=2.6))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "rubber", color="#282a2b", roughness=0.85)
    collar_placed = s3d.at(collar(), y=-113.1, z=-1)
    return s3d.group("handle_group", solid, collar_placed)


def collar(w=35.5, d=7, h=31):
    solid = s3d.extrude("collar", s3d.superellipse(w=w, d=h, n=2.3), h=d)
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "steel", color="#55595c", roughness=0.6)
    return s3d.group("collar_group", solid)
