# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-steering_rack_boot_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "steering_rack_boot_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/steering_rack_boot_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bellows():
    body = s3d.at(ribbed_body(), z=35)
    neck = s3d.at(upper_neck(), z=154.8)
    foot = s3d.at(lower_foot(), z=0)
    return s3d.assembly("bellows", body, neck, foot)


def ribbed_body(r=23.7, root=17, inner=15, crest_inner=21, pitch=8, count=15):
    outer = [(root, 0)]
    inside = [(inner, 0)]
    for i in range(count):
        outer.extend([(r, i*pitch+pitch/2), (root, (i+1)*pitch)])
        inside.extend([(crest_inner, i*pitch+pitch/2), (inner, (i+1)*pitch)])
    solid = s3d.revolve("corrugated_wall", s3d.poly(outer + list(reversed(inside))))
    s3d.material(solid, "rubber", color="#55585a")
    return s3d.group("ribbed_body", solid)


def upper_neck(root=17, shoulder=20.5, neck=9, lip=9.3, bore=5, h=31.6, shoulder_h=5.2, neck_z=21.2, collar_z=24.2, lip_z=29.2, wall=2):
    outline = [(root,0),(shoulder,shoulder_h),(12,neck_z),(neck,neck_z),(neck,collar_z),(7,collar_z),(7,lip_z),(lip,lip_z+1),(lip,h),(bore+1,h),(bore,h-1),(bore,collar_z),(7,collar_z-wall),(8,17.2),(shoulder-wall,shoulder_h),(root-wall,0)]
    solid = s3d.revolve("shoulder_mouth", s3d.poly(outline))
    s3d.material(solid, "rubber", color="#55585a")
    return s3d.group("upper_neck", solid)


def lower_foot(rim=17, foot=15, collar=17, shoulder=21, root=17, h=35.2, rim_h=2, foot_h=11, collar_h=15, taper_z=24, peak_z=30, wall=2):
    outline = [(rim-1,0),(rim,rim_h),(foot,rim_h+1),(foot,foot_h),(collar,foot_h+1),(collar,collar_h),(19,collar_h+2),(19,taper_z),(shoulder,peak_z),(root,h),(root-wall,h),(shoulder-wall,peak_z),(foot,19),(foot,13),(foot-wall,foot_h),(foot-wall,rim_h),(rim-1,0)]
    solid = s3d.revolve("foot_wall", s3d.poly(outline))
    s3d.material(solid, "rubber", color="#55585a")
    return s3d.group("lower_foot", solid)