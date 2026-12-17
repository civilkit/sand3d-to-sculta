# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_bottle_clay_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_bottle_clay_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_bottle_clay_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def vessel():
    base = s3d.at(vessel_body(), z=0.5)
    upper = s3d.at(shoulder(), z=130)
    return s3d.assembly("vessel", base, upper)


def vessel_body(h=130, wall=6):
    profile = s3d.poly([(0, 9.5), s3d.spline([(0, 9.5), (44, 8.5), (72, 0), (80, 6), (87, 12), (83, 23), (87, 33), (81, 42), (81, 85), (79, h)]), (79-wall, h), s3d.spline([(79-wall, h), (75, 85), (74, 42), (78, 33), (74, 23), (78, 13), (44, 14), (0, 15)])])
    solid = s3d.revolve("body", profile)
    s3d.material(solid, "glass", color="#87958a", roughness=0.3)
    return s3d.group("vessel_body_group", solid)


def shoulder(h=50, wall=6):
    profile = s3d.poly([(79, 0), s3d.spline([(79, 0), (84, 7), (80, 13), (42, 42), (36, h)]), (30, h), s3d.spline([(30, h), (31, 46), (37, 39), (77, 7), (73, 0)])])
    solid = s3d.revolve("sloping_shoulder", profile)
    s3d.material(solid, "glass", color="#87958a", roughness=0.3)
    neck_placed = s3d.at(neck(), z=44.5)
    return s3d.group("shoulder_group", solid, neck_placed)


def neck(h=74, outer=36, inner=30, lip=40):
    profile = s3d.poly([(outer, 0), s3d.spline([(outer, 0), (outer, 49), (outer+1, 53), (lip, 58), (lip, 68), (lip-2, 72), (32, h), (31, h-3)]), (inner, 20), (inner, 0)])
    solid = s3d.revolve("neck_and_lip", profile)
    s3d.material(solid, "glass", color="#87958a", roughness=0.3)
    return s3d.group("neck_group", solid)
