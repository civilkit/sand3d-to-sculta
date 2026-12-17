# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_lubricant_silicone_wd40_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_lubricant_silicone_wd40_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_lubricant_silicone_wd40_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def aerosol():
    can_body_placed = s3d.at(can_body(), x=1, y=1)
    shoulder_placed = s3d.at(shoulder(), x=1, y=1, z=184)
    return s3d.assembly("aerosol", can_body_placed, shoulder_placed)


def can_body(d=96, h=190, rim_d=103, rim_h=5, recess=20):
    profile = s3d.poly([(0,recess),(d/4,recess),(d/3,recess-1),(d/2-6,recess-6),(d/2-2,rim_h),(d/2,0),(rim_d/2-1,0),(rim_d/2,rim_h/2),(rim_d/2-1,rim_h),(d/2,rim_h+1),(d/2,h-9),(d/2-3,h),(0,h)])
    solid = s3d.revolve("body", profile)
    rim = s3d.at(s3d.torus("upper_rim", d=93, d_wire=3), z=h+3)
    solid = s3d.join(solid, rim)
    s3d.material(solid, "painted_metal", color="#b9b9b9")
    return s3d.group("can_body_group", solid)


def shoulder(d=84, neck_d=50, h=29):
    profile = s3d.poly([(0,0),(d/2,0),s3d.spline([(d/2,0),(d/2-2,10),(d/2-7,19),(neck_d/2,27)]),(neck_d/2,h),(0,h)])
    solid = s3d.revolve("shoulder", profile)
    s3d.material(solid, "aluminium", color="#b9b9b9")
    top_cap_placed = s3d.at(top_cap(), z=27)
    return s3d.group("shoulder_group", solid, top_cap_placed)


def top_cap(d=50, upper_d=44, h=30.3, step_h=13, recess=1):
    solid = s3d.revolve("cap", s3d.poly([(0,0),(d/2,0),(d/2,step_h),(upper_d/2,step_h+4),(upper_d/2,h),(upper_d/2-2,h),(upper_d/2-2,h-recess),(0,h-recess)]))
    s3d.material(solid, "plastic", color="#777777")
    spray_tube_placed = s3d.at(spray_tube(), x=0, y=0, z=19)
    return s3d.group("top_cap_group", solid, spray_tube_placed)


def spray_tube(length=104, sleeve_d=13, sleeve_l=18, tube_d=3.7, angle=-38, slope=2, start_x=15.8, start_y=-12.3):
    sleeve = s3d.cylinder("sleeve", d=sleeve_d, h=sleeve_l)
    tube = s3d.at(s3d.cylinder("tube", d=tube_d, h=length-sleeve_l+3), z=sleeve_l-3)
    solid = s3d.join(sleeve, tube)
    solid = s3d.at(solid, ry=90+slope, rz=angle, x=start_x, y=start_y, z=0)
    s3d.material(solid, "plastic", color="#a0a0a0")
    return s3d.group("spray_tube_group", solid)
