# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-digitalSystem_infoKiosk_vertical_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "digitalSystem_infoKiosk_vertical_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/digitalSystem_infoKiosk_vertical_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def kiosk():
    base = s3d.at(foot(), x=-6.1, y=11.5)
    panel = s3d.at(upright(), x=-6.1, y=23, z=78)
    return s3d.assembly("kiosk", base, panel)


def foot(w=787.8, d=409.2, h=88, bottom=15, corner=65, pad_d=77, pad_h=16, pitch_x=619, pitch_y=272):
    slab = s3d.at(s3d.extrude("base_outline", s3d.rect(w=w, d=d, r=corner), h=h-bottom), z=bottom)
    profile = s3d.poly([(-d/2,bottom), (d/2,bottom), (d/2,32), (42, h), (-108,h), (-153,68), (-d/2,57)])
    envelope = s3d.extrude("base_slope", profile, h=w, both=True)
    envelope = s3d.at(envelope, rx=90, rz=90)
    slab = s3d.intersect(slab, envelope)
    pads = s3d.at(s3d.cylinder("pads", d=pad_d, h=pad_h), on=s3d.grid(nx=2, ny=2, px=pitch_x, py=pitch_y))
    s3d.material(slab, "painted_metal", color="#555759")
    s3d.material(pads, "rubber", color="#292a2b")
    return s3d.group("foot_group", slab, pads)


def upright(w=723, d=56, h=1529, radius=25):
    profile = s3d.rect(w=w, d=h, r=radius)
    solid = s3d.extrude("panel", profile, h=d)
    solid = s3d.at(solid, y=d/2, z=h/2, rx=90)
    s3d.material(solid, "painted_metal", color="#494b4d")
    rear = s3d.at(rear_body(d=110, h=794), y=-62)
    return s3d.group("upright_group", solid, rear)


def rear_body(w=723, d=90, h=762, shoulder=616):
    profile = s3d.poly([(-d/2,0), (d/2,0), (d/2,h), (-d/2,shoulder)])
    solid = s3d.extrude("rear_enclosure", profile, h=w, both=True)
    solid = s3d.at(solid, rx=90, rz=90)
    s3d.material(solid, "painted_metal", color="#555759")
    return s3d.group("rear_body_group", solid)
