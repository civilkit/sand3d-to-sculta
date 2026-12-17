# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_supplies_brush_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_supplies_brush_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_supplies_brush_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def paintbrush():
    handle_placed = s3d.at(handle(), x=65.27, y=-29, z=0)
    ferrule_placed = s3d.at(ferrule(), x=65.27, y=-44.6, z=3.8)
    return s3d.assembly("paintbrush", handle_placed, ferrule_placed)


def handle(w=32, d=205, h=8, neck=15.5, grip=17.5, rise=4.8, drop=0.022):
    sections = []
    for along, width in [(0,w), (16,19), (32,neck), (75,neck), (160,grip), (180,grip), (193,13), (202,5), (d,0.6)]:
        sections.append(s3d.station(z=along, w=width, d=h, y=-(rise+h/2-drop*along), n=4.5))
    solid = s3d.at(s3d.loft("wood_handle", *sections), rx=-90)
    s3d.material(solid, "wood" if False else "birch", color="#b88a55")
    return s3d.group("handle_group", solid)


def ferrule(w=33, d=34, h=8.5, edge=1.2):
    solid = s3d.box("collar", w=w, d=d, h=h)
    solid = s3d.fillet(solid, r=edge)
    s3d.material(solid, "aluminium", color="#a5a7a8")
    bristle_bundle_placed = s3d.at(bristle_bundle(), y=-37, z=-3.7)
    return s3d.group("ferrule_group", solid, bristle_bundle_placed)


def bristle_bundle(w=32, d=46, h=14, root=8, base=2):
    solid = s3d.loft("bristles", s3d.station(z=0,w=w-3,d=h-2,y=-(base+h/2),n=3), s3d.station(z=5,w=w,d=h,y=-(base+h/2),n=4), s3d.station(z=d,w=w,d=root,y=-(base+root/2+3),n=4))
    solid = s3d.at(solid, y=-d/2, rx=-90)
    s3d.material(solid, "fabric", color="#bcb18c")
    return s3d.group("bristle_bundle_group", solid)
