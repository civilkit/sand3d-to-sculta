# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_toy_pongPaddle_bat_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_toy_pongPaddle_bat_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_toy_pongPaddle_bat_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def paddle():
    blade = s3d.at(head(), z=12.1)
    grip = s3d.at(handle(), x=-1.6, y=45, z=15.56, rx=-90)
    return s3d.assembly("paddle", blade, grip)


def head(h=7, w=152.4, nose=-109.4, shoulder=72):
    outline = s3d.spline([(0,nose),(57,-86),(w/2,-19),(65,28),(40,51),(15,shoulder),(-18,shoulder),(-40,51),(-65,28),(-w/2,-19),(-57,-86)], closed=True)
    blade = s3d.extrude("blade", outline, h=h)
    s3d.material(blade, "rubber", color="#b52b25")
    return s3d.group("head", blade)


def handle(w=30, h=28, length=107.2, neck=7, flare=26):
    grip = s3d.loft("grip", s3d.station(z=0,w=w,d=neck), s3d.station(z=13,w=w,d=20), s3d.station(z=flare,w=w,d=26), s3d.station(z=45,w=29,d=h), s3d.station(z=length-12,w=31,d=31.1), s3d.station(z=length-3,w=31,d=30), s3d.station(z=length,w=20,d=27))
    s3d.material(grip, "birch", color="#c69b65")
    return s3d.group("handle", grip)
