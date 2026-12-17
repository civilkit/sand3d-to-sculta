# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_pencil_watercolor_burntSienna_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_pencil_watercolor_burntSienna_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_pencil_watercolor_burntSienna_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rod():
    main = s3d.at(shaft(), x=-0.865, z=0.024)
    return s3d.assembly("rod", main)


def shaft(length=187.5, diameter=8.334, rim=2.0, nose_x=93.25):
    core = s3d.cylinder("shaft", d=diameter, h=length)
    core = s3d.fillet(core, r=rim, edges="bottom")
    core = s3d.at(core, x=-length / 2, z=diameter / 2, ry=90)
    s3d.material(core, kind="steel", color="#888888")
    nose = s3d.at(pointed_end(), x=nose_x, z=0)
    return s3d.group("shaft", core, nose)


def pointed_end(length=12, diameter=8.334, tip_d=1.6, rounding=0.6):
    nose = s3d.cone("nose", d=diameter, h=length, d2=tip_d)
    nose = s3d.fillet(nose, r=rounding, edges="top")
    nose = s3d.at(nose, z=diameter / 2, ry=90)
    s3d.material(nose, kind="steel", color="#888888")
    return s3d.group("pointed_end", nose)