# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_hammer_crossPeen_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_hammer_crossPeen_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_hammer_crossPeen_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sledgehammer():
    head = s3d.at(hammer_head(), x=-70.66, y=126, z=0.065)
    shaft = s3d.at(handle(), x=-70.66, y=-71, z=4.63)
    return s3d.assembly("sledgehammer", head, shaft)


def hammer_head(w=129.6, d=45.5, h=45.13, bevel=3, shoulder=29, middle=43):
    head = s3d.loft("forged_head",
        s3d.station(z=0, w=d-bevel*2, d=h-bevel*2, n=2),
        s3d.station(z=bevel, w=d, d=h, n=2.3),
        s3d.station(z=bevel*2, w=d, d=h, n=2.3),
        s3d.station(z=shoulder, w=d, d=h, n=2.3),
        s3d.station(z=middle, w=d, d=h, n=8),
        s3d.station(z=w/2, w=d, d=h, n=8),
        s3d.station(z=w-middle, w=d, d=h, n=8),
        s3d.station(z=w-shoulder, w=d, d=h, n=2.3),
        s3d.station(z=w-bevel*2, w=d, d=h, n=2.3),
        s3d.station(z=w-bevel, w=d, d=h, n=2.3),
        s3d.station(z=w, w=d-bevel*2, d=h-bevel*2, n=2))
    head = s3d.at(head, x=-w/2, z=h/2, ry=90)
    s3d.material(head, "steel", color="#55585b", roughness=0.55)
    return s3d.group("hammer_head", head)


def handle(w=44, d=350, h=36):
    shaft = s3d.loft("handle_body",
        s3d.station(z=0, w=19, d=h, n=3),
        s3d.station(z=4, w=37, d=35, n=2),
        s3d.station(z=12, w=w, d=33),
        s3d.station(z=37, w=40, d=28),
        s3d.station(z=70, w=34, d=26),
        s3d.station(z=136, w=31, d=25),
        s3d.station(z=202, w=28, d=20),
        s3d.station(z=268, w=26, d=19),
        s3d.station(z=310, w=29, d=21),
        s3d.station(z=d, w=35, d=24))
    shaft = s3d.at(shaft, y=-d/2, z=h/2, rx=-90)
    s3d.material(shaft, "rubber", color="#292b2d", roughness=0.75)
    return s3d.group("handle", shaft)
