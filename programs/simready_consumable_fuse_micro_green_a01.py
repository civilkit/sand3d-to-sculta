# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_fuse_micro_green_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_fuse_micro_green_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_fuse_micro_green_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def wrapped_candy():
    core = s3d.at(middle(), z=0.5)
    cap = s3d.at(end_wrap(), y=-19.7)
    other = s3d.at(opposite_wrap(), y=19.7)
    return s3d.assembly("wrapped_candy", core, cap, other)


def middle(diameter=12.3, length=28, neck=9.2):
    r = diameter / 2
    profile = s3d.poly([(0, -length/2), (neck/2, -length/2), s3d.spline([(neck/2, -length/2), (r*0.94, -length*0.4), (r, -length*0.27), (r, length*0.27), (r*0.94, length*0.4), (neck/2, length/2)]), (0, length/2)])
    solid = s3d.revolve("middle", profile)
    solid = s3d.at(solid, rx=90, z=r)
    s3d.material(solid, "plastic", color="#dfaa46", roughness=0.4)
    return s3d.group("middle", solid)


def end_wrap(diameter=13.25, length=13.56, neck=9.2, rim=0.65):
    r = diameter/2
    profile = s3d.poly([(0, -length/2), (r-rim, -length/2), s3d.spline([(r-rim, -length/2), (r, -length/2+rim), (r, length/2-3*rim), (r-rim/2, length/2-rim), (neck/2, length/2)]), (0, length/2)])
    solid = s3d.at(s3d.revolve("end_wrap", profile), rx=-90, z=r)
    s3d.material(solid, "plastic", color="#d15b36", roughness=0.4)
    return s3d.group("end_wrap", solid)


def opposite_wrap(diameter=13.25, length=13.56, neck=9.2, rim=0.65):
    r = diameter/2
    profile = s3d.poly([(0, -length/2), (neck/2, -length/2), s3d.spline([(neck/2, -length/2), (r-rim/2, -length/2+rim), (r, -length/2+3*rim), (r, length/2-rim), (r-rim, length/2)]), (0, length/2)])
    solid = s3d.at(s3d.revolve("opposite_wrap", profile), rx=-90, z=r)
    s3d.material(solid, "plastic", color="#d15b36", roughness=0.4)
    return s3d.group("opposite_wrap", solid)
