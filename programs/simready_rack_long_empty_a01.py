# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-rack_long_empty_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "rack_long_empty_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/rack_long_empty_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def rack():
    frame = s3d.at(end_frame(), x=-1936.5, y=0, z=0)
    twin = s3d.transform(s3d.copy(frame), mirror="x")
    low = s3d.at(lower_shelf(), x=0, y=0, z=343)
    high = s3d.at(upper_shelf(), x=0, y=0, z=2346)
    return s3d.assembly("rack", frame, twin, low, high)


def end_frame(w=127, d=1000, h=3010, channel_d=84, t=14, foot_d=221, foot_h=10, bar=31, low=214, mid=1514, high=2798, diagonal_low=400, diagonal_rise=1000):
    profile = s3d.poly([(-w/2,-channel_d/2), (w/2,-channel_d/2), (w/2,channel_d/2), (w/2-t,channel_d/2), (w/2-t,-channel_d/2+t), (-w/2+t,-channel_d/2+t), (-w/2+t,channel_d/2), (-w/2,channel_d/2)])
    post = s3d.at(s3d.extrude("folded_upright", profile, h=h), y=-d/2+channel_d/2)
    other = s3d.transform(s3d.copy(post), mirror="y")
    foot = s3d.at(s3d.box("foot", w=w, d=foot_d, h=foot_h), y=-d/2+foot_d/2)
    foot2 = s3d.transform(s3d.copy(foot), mirror="y")
    rails=[]
    for level in (low, mid, high):
        rails.append(s3d.at(s3d.box("horizontal_brace", w=bar, d=d-t, h=bar), z=level-bar/2))
    span=d-channel_d
    length=math.sqrt(span*span+diagonal_rise*diagonal_rise)
    angle=math.degrees(math.atan2(span,diagonal_rise))
    diag=s3d.at(s3d.box("diagonal_brace", w=bar, d=bar, h=length), y=span/2, z=diagonal_low, rx=angle)
    diag2=s3d.at(s3d.box("diagonal_brace", w=bar, d=bar, h=length), y=-span/2, z=mid+channel_d, rx=-angle)
    result=s3d.group("end_frame", post, other, foot, foot2, rails, diag, diag2)
    s3d.material(result, "painted_metal", color="#858985")
    return result


def lower_shelf(w=3740, d=1004, h=160, deck=47, beam=86):
    slab=s3d.at(s3d.box("deck", w=w, d=d, h=deck), z=h-deck)
    rail=s3d.at(s3d.box("edge_beam", w=w, d=beam, h=h), y=(d-beam)/2)
    twin=s3d.transform(s3d.copy(rail), mirror="y")
    solid=s3d.join(slab, rail, twin)
    s3d.material(solid, "painted_metal", color="#858985")
    return s3d.group("lower_shelf", solid)


def upper_shelf(w=3740, d=1004, h=160, deck=47, beam=86):
    slab=s3d.at(s3d.box("deck", w=w, d=d, h=deck), z=h-deck)
    rail=s3d.at(s3d.box("edge_beam", w=w, d=beam, h=h), y=(d-beam)/2)
    twin=s3d.transform(s3d.copy(rail), mirror="y")
    solid=s3d.join(slab, rail, twin)
    s3d.material(solid, "painted_metal", color="#858985")
    return s3d.group("upper_shelf", solid)
