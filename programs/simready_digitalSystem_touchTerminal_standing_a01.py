# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-digitalSystem_touchTerminal_standing_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "digitalSystem_touchTerminal_standing_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/digitalSystem_touchTerminal_standing_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pedestal():
    foot = s3d.at(base(), x=9.24, y=-14, z=0)
    return s3d.assembly("pedestal", foot)


def base(w=560.8, d=315, h=14, r=23):
    plate = s3d.extrude("plinth", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(plate, "painted_metal", color="#777979")
    upright = s3d.at(bent_upright(), x=0, y=14, z=h-4)
    return s3d.group("base", plate, upright)


def bent_upright(w=446, front=67, rear=22, knee=970, h=1208, tip_y=-193, tip_back=-224, rib_w=124, rib_d=47, rib_r=20):
    outline = s3d.poly([(rear,0), (front,0), (front,knee), s3d.spline([(front,knee),(front-2,knee+10),(front-10,knee+25)]), (tip_y,h), (tip_back,h-28), (2,knee-2), s3d.spline([(2,knee-2),(rear-5,knee-23),(rear,knee-48)]), (rear,0)])
    slab = s3d.at(s3d.extrude("bent_panel", outline, h=w), x=-w/2, rx=90, rz=90)
    rib = s3d.at(s3d.extrude("back_rib", s3d.rect(w=rib_w, d=rib_d+4, r=rib_r), h=knee-35), y=rear-rib_d/2)
    s3d.join(slab, rib)
    s3d.material(slab, "painted_metal", color="#777979")
    return s3d.group("bent_upright", slab)
