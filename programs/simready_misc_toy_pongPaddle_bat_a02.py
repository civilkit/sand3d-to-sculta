# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_toy_pongPaddle_bat_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_toy_pongPaddle_bat_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_toy_pongPaddle_bat_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def paddle():
    head = s3d.at(paddle_head(), x=-2.3, y=21.3, z=12.1)
    return s3d.assembly("paddle", head)


def paddle_head(w=152.5, d=175, h=7):
    outline = s3d.spline([(0,-96),(30,-78),(65,-48),(76,-5),(66,48),(38,79),(0,d/2),(-38,79),(-66,48),(-76,-5),(-65,-48),(-30,-78)], closed=True)
    head = s3d.extrude("blade", outline, h=h)
    head = s3d.fillet(head, r=0.8)
    s3d.material(head, "rubber", color="#b52224")
    grip = s3d.at(handle(), x=-0.7, y=-174.2, z=h/2)
    return s3d.group("paddle_head", head, grip)


def handle(w=31, h=31.16, length=110):
    grip = s3d.loft("grip", s3d.station(z=0,w=20,d=28), s3d.station(z=3,w=30,d=h), s3d.station(z=11,w=w,d=31), s3d.station(z=32,w=30,d=29), s3d.station(z=63,w=28,d=28), s3d.station(z=73,w=28,d=27), s3d.station(z=83,w=33,d=26,n=1.5), s3d.station(z=93,w=55,d=21,n=1.2), s3d.station(z=100,w=76,d=15,n=1.2), s3d.station(z=length,w=103,d=7,n=4))
    grip = s3d.at(grip, rx=-90)
    s3d.material(grip, "oak", color="#b88b55")
    return s3d.group("handle", grip)
