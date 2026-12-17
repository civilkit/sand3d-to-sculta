# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_pry_bar_23_6in_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_pry_bar_23_6in_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_pry_bar_23_6in_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def prybar():
    bar = s3d.at(shaft(), x=180.1, y=-120.5, z=16.8)
    grip = s3d.at(handle(), x=180.1, y=183.25, z=0.48)
    return s3d.assembly("prybar", bar, grip)


def shaft(w=13, h=12, d=486, blade_w=28, rise=17):
    stations = [s3d.station(z=0, w=w, d=h, n=8),
                s3d.station(z=432, w=w, d=h, n=8),
                s3d.station(z=448, w=24, d=8, y=5, n=8),
                s3d.station(z=459, w=blade_w, d=5, y=8, n=8),
                s3d.station(z=d, w=16, d=2, y=rise, n=8)]
    segments = [s3d.loft("bar_segment", a, b) for a,b in zip(stations[:-1], stations[1:])]
    bar = s3d.join(segments[0], *segments[1:])
    bar = s3d.at(bar, rx=90, y=d/2, z=h/2)
    s3d.material(bar, "steel", color="#777b7e")
    return s3d.group("shaft", bar)


def handle(w=45.64, d=125.5, h=45.64):
    sections = [(0,34,2), (6,40,2), (15.5,w,2), (20.5,34,2), (35.5,36,2.9), (114.5,36,2.9), (118.5,30,2), (123,14,2), (d,4,2)]
    stations = [s3d.station(z=p, w=diam, d=diam, n=n) for p,diam,n in sections]
    segments = [s3d.loft("grip_segment", a, b) for a,b in zip(stations[:-1],stations[1:])]
    grip = s3d.join(segments[0], *segments[1:])
    grip = s3d.at(grip, rx=-90, y=-d/2, z=h/2)
    s3d.material(grip, "plastic", color="#303238", roughness=0.45)
    return s3d.group("handle", grip)
