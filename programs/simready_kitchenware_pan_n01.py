# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_pan_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_pan_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_pan_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def frying_pan():
    pan_placed = s3d.at(pan(), z=0.2)
    handle_neck_placed = s3d.at(handle_neck(), y=-125, z=23)
    return s3d.assembly("frying_pan", pan_placed, handle_neck_placed)


def pan(r=102, h=43, floor=4, flat=74):
    profile = s3d.poly([(0, 0), (flat, 0), s3d.spline([(flat, 0), (83, 3), (95, 16), (r, 40)]), (r-1, h), (r-4, h), s3d.spline([(r-4, h), (94, 23), (85, 10), (flat, floor)]), (0, floor)])
    solid = s3d.revolve("bowl", profile)
    s3d.material(solid, "aluminium", color="#454747", roughness=0.6)
    return s3d.group("pan_group", solid)


def handle_neck(w=28, d=66, h=21, angle=-5.4, neck_w=21, neck_h=8, shoulder_d=25):
    solid = s3d.at(s3d.box("neck", w=neck_w, d=d, h=neck_h), z=5, rx=angle)
    shoulder = s3d.at(s3d.box("pan_shoulder", w=w, d=shoulder_d, h=13), y=14, z=2, rx=angle)
    s3d.fillet(shoulder, r=3)
    outer = s3d.at(s3d.box("grip_shoulder", w=w, d=12, h=14), y=-31, z=7, rx=angle)
    s3d.fillet(outer, r=3)
    solid = s3d.join(solid, shoulder, outer)
    s3d.material(solid, "brushed_steel", color="#999b9b")
    handle_grip_placed = s3d.at(handle_grip(), y=-80.3, z=12)
    return s3d.group("handle_neck_group", solid, handle_grip_placed)


def handle_grip(w=29, d=104.6, h=14, angle=-5.4, rounding=4):
    solid = s3d.box("grip", w=w, d=d, h=h)
    s3d.fillet(solid, r=rounding)
    solid = s3d.at(solid, rx=angle)
    s3d.material(solid, "plastic", color="#242525", roughness=0.55)
    return s3d.group("handle_grip_group", solid)
