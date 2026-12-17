# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_tamper_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_tamper_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_tamper_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def spatula():
    grip_placed = s3d.at(grip(), x=-27.81, y=3.8, z=0.25)
    shaft_placed = s3d.at(shaft(), x=-27.81, y=-85.7, z=12.15)
    return s3d.assembly("spatula", grip_placed, shaft_placed)


def grip(w=28.92, d=130, h=28.8):
    curve = s3d.spline([(3, 0), (5.8, 5), (6, 12), (10, 27), (11, 49), (13.6, 63), (w / 2, 78), (13.5, 102), (12, 114), (9, 123), (0, d)])
    profile = s3d.poly([(0, 0), curve, (0, 0)])
    solid = s3d.revolve("grip", profile)
    solid = s3d.at(solid, rx=-90, y=-d / 2, z=h / 2)
    s3d.material(solid, "rubber", color="#343638")
    return s3d.group("grip_group", solid)


def shaft(w=5, d=51, h=5):
    solid = s3d.cone("shaft", d=2.3, d2=w, h=d)
    solid = s3d.at(solid, rx=-90, y=-d / 2, z=h / 2)
    s3d.material(solid, "steel", color="#a4a6a8")
    end_slab_placed = s3d.at(end_slab(), y=-31.6, z=1)
    return s3d.group("shaft_group", solid, end_slab_placed)


def end_slab(w=10, d=15, h=3):
    solid = s3d.box("end_slab", w=w, d=d, h=h)
    s3d.material(solid, "steel", color="#a4a6a8")
    return s3d.group("end_slab_group", solid)
