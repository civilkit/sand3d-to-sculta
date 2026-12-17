# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_supplies_brush_a09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_supplies_brush_a09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_supplies_brush_a09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def brush():
    base = s3d.at(handle(), x=6.027, y=-27.031, z=0)
    return s3d.assembly("brush", base)


def handle(w=8.5, d=143.5, h=8.684, tip=4.2):
    solid = s3d.loft("handle", s3d.station(z=0, w=tip, d=tip), s3d.station(z=d*0.1, w=5.1, d=5.1), s3d.station(z=d*0.35, w=6.8, d=6.8), s3d.station(z=d*0.6, w=8.1, d=8.1), s3d.station(z=d*0.8, w=w, d=h), s3d.station(z=d*0.9, w=w, d=h), s3d.station(z=d, w=7.8, d=7.8))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "painted_metal", color="#333943")
    child = s3d.at(neck(), y=85.1, z=(h-7.8)/2)
    return s3d.group("handle_group", solid, child)


def neck(w=7.8, d=28.7, h=7.8, end=6.0):
    solid = s3d.cone("neck", d=w, h=d, d2=end)
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "aluminium", color="#a3a6aa")
    child = s3d.at(tuft(), y=21.1, z=(h-8.5)/2)
    return s3d.group("neck_group", solid, child)


def tuft(w=8.2, d=14.8, h=8.5, root=6.0):
    solid = s3d.loft("tuft", s3d.station(z=0, w=root, d=root), s3d.station(z=d*0.8, w=w, d=h), s3d.station(z=d, w=w, d=h))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "fabric", color="#b29c7e")
    return s3d.group("tuft_group", solid)
