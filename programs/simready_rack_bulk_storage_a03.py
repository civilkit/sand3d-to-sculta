# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-rack_bulk_storage_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "rack_bulk_storage_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/rack_bulk_storage_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def shelving():
    base = s3d.at(bottom_shelf(), z=130)
    frame = s3d.at(end_frame(), x=1200)
    twin = s3d.transform(s3d.copy(frame), mirror="x")
    middle = s3d.at(middle_shelf(), z=1220)
    top = s3d.at(top_shelf(), z=2311)
    return s3d.assembly("shelving", base, frame, twin, middle, top)


def bottom_shelf(w=2351, d=1223, h=88, deck=18, t=12):
    solid = shelf_pan(w=w, d=d, h=h, deck=deck, t=t)
    return s3d.group("bottom_shelf", solid)


def shelf_pan(w, d, h, deck, t):
    panel = s3d.at(s3d.box("deck", w=w, d=d, h=deck), z=h-deck)
    rail = s3d.box("edge", w=w, d=t, h=h)
    rail = s3d.at(rail, y=(d-t)/2)
    other = s3d.at(s3d.copy(rail), y=-(d-t)/2)
    end = s3d.at(s3d.box("end_edge", w=t, d=d, h=deck+t), x=(w-t)/2, z=h-deck-t)
    image = s3d.transform(s3d.copy(end), mirror="x")
    panel = s3d.join(panel, rail, other, end, image)
    s3d.material(panel, "painted_metal", color="#85898b")
    return panel


def end_frame(w=44, d=1227, h=2435, post_d=32, t=12.3, tie_w=24, tie_h=25, brace_w=23, brace_d=24, span=1160, rise=707, low=320, upper=1520):
    profile = s3d.poly([(-w/2,-post_d/2),(w/2,-post_d/2),(w/2,post_d/2),(w/2-t,post_d/2),(w/2-t,-post_d/2+t),(-w/2+t,-post_d/2+t),(-w/2+t,post_d/2),(-w/2,post_d/2)])
    post = s3d.at(s3d.extrude("upright", profile, h=h), y=(d-post_d)/2)
    back = s3d.at(s3d.copy(post), y=-(d-post_d)/2)
    solids = [post, back]
    for height in (150,1316,2356):
        tie = s3d.at(s3d.box("tie", w=tie_w, d=d-post_d, h=tie_h), z=height-tie_h/2)
        solids.append(tie)
    length = math.sqrt(span**2+rise**2)
    angle = math.degrees(math.atan2(span,rise))
    lower = s3d.at(s3d.box("lower_brace", w=brace_w, d=brace_d, h=length), y=span/2, z=low, rx=angle)
    higher = s3d.at(s3d.box("upper_brace", w=brace_w, d=brace_d, h=length), y=-span/2, z=upper, rx=-angle)
    solids.extend([lower,higher])
    for solid in solids:
        s3d.material(solid, "painted_metal", color="#85898b")
    return s3d.group("end_frame", solids)


def middle_shelf(w=2351, d=1223, h=88, deck=18, t=12):
    solid = shelf_pan(w=w, d=d, h=h, deck=deck, t=t)
    return s3d.group("middle_shelf", solid)


def top_shelf(w=2351, d=1223, h=88, deck=18, t=12):
    solid = shelf_pan(w=w, d=d, h=h, deck=deck, t=t)
    return s3d.group("top_shelf", solid)
