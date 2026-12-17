# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_rollingPin_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_rollingPin_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_rollingPin_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rolling_pin():
    barrel_placed = s3d.at(barrel(), z=0.59)
    handles_placed = s3d.at(handles(), z=17.34)
    return s3d.assembly("rolling_pin", barrel_placed, handles_placed)


def barrel(diameter=67.5, length=243, rim=7):
    solid = s3d.cylinder("barrel", d=diameter, h=length)
    solid = s3d.fillet(solid, r=rim)
    solid = s3d.at(solid, rx=90, y=length / 2, z=diameter / 2)
    s3d.material(solid, kind="birch", color="#c69a61")
    return s3d.group("barrel_group", solid)


def handles(radius=17, root=120, neck=150, swell=202, tip=220.1):
    curve = s3d.spline(pts=[(radius, root), (13, 133), (10.5, neck), (13, 174), (16, 191), (radius, swell), (14, 213), (8, 218), (0, tip)])
    profile = s3d.poly(pts=[(0, root), (radius, root), curve, (0, root)])
    grip = s3d.revolve("grip", profile)
    grip = s3d.at(grip, rx=-90, z=radius)
    twin = s3d.transform(s3d.copy(grip), mirror="y")
    s3d.material(grip, kind="birch", color="#c69a61")
    s3d.material(twin, kind="birch", color="#c69a61")
    return s3d.group("handles_group", grip, twin)
