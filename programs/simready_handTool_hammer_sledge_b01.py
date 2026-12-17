# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_hammer_sledge_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_hammer_sledge_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_hammer_sledge_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def hammer():
    head = s3d.at(hammer_head(), x=-39.83, y=-81.4, z=0.12)
    return s3d.assembly("hammer", head)


def hammer_head(w=111.5, d=36.3, h=37.32, tip_d=14, shoulder=42, neck=78):
    head = s3d.loft("forged_head",
        s3d.station(z=0, w=h, d=tip_d, n=8),
        s3d.station(z=shoulder, w=h, d=d, n=8),
        s3d.station(z=neck, w=h, d=d, n=8),
        s3d.station(z=w, w=h, d=d, n=3.5))
    head = s3d.at(head, x=-w/2, z=h/2, ry=90)
    s3d.material(head, "steel", color="#656970", roughness=0.42)
    shaft = s3d.at(handle(), x=3.33, y=133.9, z=3.68)
    return s3d.group("hammer_head", head, shaft)


def handle(w=37, d=231.5, h=30, waist=28, mid=30, collar_w=34, collar_l=7, butt_l=8):
    shaft = s3d.loft("handle_body",
        s3d.station(z=0, w=collar_w, d=h, n=2.5),
        s3d.station(z=30, w=waist, d=waist, n=2.5),
        s3d.station(z=75, w=waist, d=waist, n=2.5),
        s3d.station(z=135, w=mid, d=waist, n=2.5),
        s3d.station(z=185, w=waist, d=waist, n=2.5),
        s3d.station(z=d-butt_l, w=w, d=waist, n=2.5),
        s3d.station(z=d, w=w-4, d=24, n=2.5))
    shaft = s3d.at(shaft, y=-d/2, z=h/2, rx=-90)
    s3d.material(shaft, "rubber", color="#303136", roughness=0.7)
    collar = s3d.extrude("entry_collar", s3d.superellipse(w=collar_w+1, d=h+1, n=2.5), h=collar_l)
    collar = s3d.at(collar, y=-d/2, z=h/2, rx=-90)
    s3d.material(collar, "steel", color="#656970", roughness=0.42)
    return s3d.group("handle", shaft, collar)
