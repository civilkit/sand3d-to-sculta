# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_raspatory_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_raspatory_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_raspatory_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def spatula():
    handle_placed = s3d.at(handle(), x=-31.64, y=2.5, z=-0.11)
    shaft_placed = s3d.at(shaft(), x=-31.64, y=-88, z=11.29)
    return s3d.assembly("spatula", handle_placed, shaft_placed)


def handle(h=28.8, profile=((2.5, -67.5), (5.8, -59), (6, -47), (10.2, -33), (10.5, -20), (12.5, -6), (14.3, 10), (14.4, 23), (11.5, 55), (8.8, 63), (0, 68))):
    outline = s3d.poly([(0, profile[0][1]), profile[0], s3d.spline(profile)])
    solid = s3d.revolve("handle", outline)
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "rubber", color="#30343a")
    return s3d.group("handle_group", solid)


def shaft(w=6, d=57, tip=2):
    solid = s3d.cone("shaft", d=tip, h=d, d2=w)
    solid = s3d.at(solid, rx=-90, y=-d/2, z=w/2)
    s3d.material(solid, "brushed_steel", color="#aeb4b9")
    paddle_placed = s3d.at(paddle(), y=-33, z=2.5)
    return s3d.group("shaft_group", solid, paddle_placed)


def paddle(w=6, d=22.8, h=1):
    solid = s3d.extrude("paddle", s3d.rect(w=w, d=d, r=w/2-0.1), h=h)
    s3d.material(solid, "brushed_steel", color="#aeb4b9")
    return s3d.group("paddle_group", solid)
