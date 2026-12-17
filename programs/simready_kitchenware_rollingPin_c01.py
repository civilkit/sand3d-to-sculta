# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_rollingPin_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_rollingPin_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_rollingPin_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rolling_pin():
    body = s3d.at(barrel(), y=0.5)
    return s3d.assembly("rolling_pin", body)


def barrel(diameter=38, length=222, shoulder=5):
    solid = s3d.cylinder("barrel", d=diameter, h=length)
    solid = s3d.fillet(solid, r=shoulder, edges="top bottom")
    solid = s3d.at(solid, rx=90, y=length / 2, z=diameter / 2)
    s3d.material(solid, kind="birch", color="#c69a61")
    grip = s3d.at(handle(), y=-150.5, z=8)
    end = s3d.at(end_handle(), y=150, z=8)
    return s3d.group("barrel_group", solid, grip, end)


def handle(length=80, root=11, neck=7.5, swell=9, tip=0.5):
    outline = s3d.poly([(0, 0), (root, 0), s3d.spline([(root, 0), (9, 12), (neck, 32), (neck, 45), (swell, 63), (8, 69), (5.5, 76), (tip, length)]), (0, length)])
    solid = s3d.revolve("handle", profile=outline)
    solid = s3d.at(solid, rx=90, y=length / 2, z=root)
    s3d.material(solid, kind="birch", color="#c69a61")
    return s3d.group("handle_group", solid)


def end_handle(length=81, root=11, neck=7.5, swell=9, tip=0.5):
    outline = s3d.poly([(0, 0), (root, 0), s3d.spline([(root, 0), (9, 12), (neck, 32), (neck, 45), (swell, 64), (8, 70), (5.5, 77), (tip, length)]), (0, length)])
    solid = s3d.revolve("end_handle", profile=outline)
    solid = s3d.at(solid, rx=-90, y=-length / 2, z=root)
    s3d.material(solid, kind="birch", color="#c69a61")
    return s3d.group("end_handle_group", solid)
