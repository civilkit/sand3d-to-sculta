# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-bodyPart_side_skirt_left_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "bodyPart_side_skirt_left_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/bodyPart_side_skirt_left_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def finned_strip():
    strip = s3d.at(flat_strip(), x=18.81, y=0.404, z=0)
    return s3d.assembly("finned_strip", strip)


def flat_strip(w=1970, d=140.4, h=21, neck=47, pad=84, long_pad=296, short_pad=275, middle=656, shoulder=220):
    low = -d/2
    edge = low + pad
    back = edge-neck
    high = d/2
    outline = [(-w/2,low),(-w/2+long_pad,low),(-w/2+long_pad,back),(w/2-short_pad,back),(w/2-short_pad,low),(w/2,low),(w/2,edge),(middle/2+shoulder,edge),(middle/2+shoulder/2,edge+15),(middle/2,high),(-middle/2,high),(-middle/2-shoulder/2,edge+15),(-middle/2-shoulder,edge),(-w/2,edge)]
    plate = s3d.extrude("strip", s3d.poly(outline), h=h)
    s3d.material(plate, "steel", color="#808080")
    a = s3d.at(long_fin(), x=-w/2+150, y=low+10, z=h-1)
    b = s3d.at(short_fin(), x=w/2-137.5, y=low+10, z=h-1)
    return s3d.group("flat_strip", plate, a, b)


def long_fin(w=300, d=20, h=107, toe=28, knee=136, drop=18):
    profile = s3d.poly([(-w/2,0),(w/2-toe,0),(-w/2+knee,h-drop),(-w/2,h)])
    fin = s3d.at(s3d.extrude("long_fin", profile, h=d), y=d/2, rx=90)
    s3d.material(fin, "steel", color="#808080")
    return s3d.group("long_fin", fin)


def short_fin(w=275, d=20, h=107, toe=28, knee=105, drop=18):
    profile = s3d.poly([(-w/2+toe,0),(w/2,0),(w/2,h),(w/2-knee,h-drop)])
    fin = s3d.at(s3d.extrude("short_fin", profile, h=d), y=d/2, rx=90)
    s3d.material(fin, "steel", color="#808080")
    return s3d.group("short_fin", fin)