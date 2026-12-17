# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_mirror_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_mirror_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_mirror_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def dental_mirror():
    grip_placed = s3d.at(grip(), x=-19.36, y=-64.64, z=0)
    stem_placed = s3d.at(stem(), x=-19.36, y=17.5, z=1.05)
    return s3d.assembly("dental_mirror", grip_placed, stem_placed)


def grip(diameter=3.9, length=96, taper_length=6, tip=1.8):
    barrel = s3d.at(s3d.cylinder("barrel", d=diameter, h=length-taper_length), y=-length/2, z=diameter/2, rx=-90)
    taper = s3d.at(s3d.cone("transition", d=diameter, d2=tip, h=taper_length), y=length/2-taper_length-0.1, z=diameter/2, rx=-90)
    solid = s3d.join(barrel, taper)
    s3d.material(solid, kind="brushed_steel", color="#999999")
    return s3d.group("grip_group", solid)


def stem(diameter=1.8, length=64.5):
    solid = s3d.at(s3d.cylinder("shaft", d=diameter, h=length), y=-length/2, z=diameter/2, rx=-90)
    s3d.material(solid, kind="chrome", color="#aaaaaa")
    mirror_head_placed = s3d.at(mirror_head(), y=43.05, z=0.55)
    return s3d.group("stem_group", solid, mirror_head_placed)


def mirror_head(diameter=26.89, thickness=2.4, height=13.32, tilt=25, rim=1):
    disk = s3d.cylinder("mirror_back", d=diameter, h=thickness-rim)
    lip = s3d.at(s3d.tube("raised_rim", d=diameter, d_in=diameter-2*rim, h=rim+0.1), z=thickness-rim-0.1)
    disk = s3d.join(disk, lip)
    s3d.material(disk, kind="chrome", color="#aaaaaa")
    face = s3d.at(s3d.cylinder("mirror_face", d=diameter-2*rim+0.1, h=rim/2), z=thickness-rim-0.1)
    s3d.material(face, kind="chrome", color="#bbbbbb", roughness=0.05)
    head = s3d.group("head", disk, face)
    head = s3d.at(head, rx=tilt, y=thickness*math.sin(math.radians(tilt))/2, z=height/2-thickness*math.cos(math.radians(tilt))/2)
    return s3d.group("mirror_head_group", head)
