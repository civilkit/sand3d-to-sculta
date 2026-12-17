# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-bodyPart_side_skirt_right_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "bodyPart_side_skirt_right_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/bodyPart_side_skirt_right_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def formed_strip():
    plate = s3d.at(flat_strip(), x=-14.77, y=-22.64, z=0.23)
    return s3d.assembly("formed_strip", plate)


def flat_strip(w=1970, d=140.4, h=21, neck=48, foot=84, inner=705, shoulder=540, knee=455, middle=325):
    top = d / 2
    low = -d / 2
    edge = top - foot
    rim = edge + neck
    outline = s3d.poly([(-w/2,edge),(-shoulder,edge),(-knee,edge-15),(-middle-32,low+5),(-middle,low),(middle,low),(middle+32,low+5),(knee,edge-15),(shoulder,edge),(w/2,edge),(w/2,top),(inner,top),(inner,rim),(-inner,rim),(-inner,top),(-w/2,top)])
    plate = s3d.extrude("strip", outline, h=h)
    s3d.material(plate, "steel", color="#777777")
    long_wall = s3d.at(long_end_wall(), x=-835, y=60, z=h-5)
    short_wall = s3d.at(short_end_wall(), x=847.5, y=60, z=h-5)
    return s3d.group("flat_strip", plate, long_wall, short_wall)


def long_end_wall(w=300, d=20, h=111, crest=141, drop=16):
    profile = s3d.poly([(-w/2,0),(w/2,0),(w/2-4,5),(-w/2+crest,h-drop),(-w/2,h)])
    wall = s3d.at(s3d.extrude("long_wall", profile, h=d), y=d/2, rx=90)
    s3d.material(wall, "steel", color="#777777")
    return s3d.group("long_end_wall", wall)


def short_end_wall(w=275, d=20, h=111, crest=116, drop=16):
    profile = s3d.poly([(-w/2,0),(w/2,0),(w/2,h),(w/2-crest,h-drop),(-w/2+4,5)])
    wall = s3d.at(s3d.extrude("short_wall", profile, h=d), y=d/2, rx=90)
    s3d.material(wall, "steel", color="#777777")
    return s3d.group("short_end_wall", wall)
