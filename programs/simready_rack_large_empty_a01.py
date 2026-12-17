# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-rack_large_empty_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "rack_large_empty_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/rack_large_empty_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rack():
    base = s3d.at(bottom_shelf(), z=342)
    upper = s3d.at(top_shelf(), z=2217)
    frame = s3d.at(end_frame(), x=1933)
    twin = s3d.transform(s3d.copy(frame), mirror="x")
    return s3d.assembly("rack", base, upper, frame, twin)


def bottom_shelf(w=3993, d=1987, h=161, deck_w=3729, deck_t=48, beam_d=85, rib_w=70, rib_top=110, rib_h=76, pitch=231.5, count=16):
    deck = s3d.at(s3d.box("deck", w=deck_w, d=d, h=deck_t), z=h-deck_t)
    beam = s3d.at(s3d.box("beam", w=w, d=beam_d, h=h), y=(d-beam_d)/2)
    other = s3d.at(s3d.copy(beam), y=-(d-beam_d)/2)
    rib = s3d.extrude("rib", s3d.poly([(-rib_w/2,0),(rib_w/2,0),(rib_top/2,rib_h),(-rib_top/2,rib_h)]), h=d-2*beam_d)
    ribs = s3d.at(rib, on=s3d.grid(nx=count, px=pitch), rx=90, y=(d-2*beam_d)/2, z=h-deck_t-rib_h+2)
    s3d.join(deck, beam, other, ribs)
    s3d.material(deck, "painted_metal", color="#858889")
    return s3d.group("bottom_shelf", deck)


def top_shelf(w=3993, d=1987, h=160, deck_w=3729, deck_t=50, beam_d=85, rib_w=70, rib_top=110, rib_h=75, pitch=231.5, count=16):
    deck = s3d.at(s3d.box("deck", w=deck_w, d=d, h=deck_t), z=h-deck_t)
    beam = s3d.at(s3d.box("beam", w=w, d=beam_d, h=h), y=(d-beam_d)/2)
    other = s3d.at(s3d.copy(beam), y=-(d-beam_d)/2)
    rib = s3d.extrude("rib", s3d.poly([(-rib_w/2,0),(rib_w/2,0),(rib_top/2,rib_h),(-rib_top/2,rib_h)]), h=d-2*beam_d)
    ribs = s3d.at(rib, on=s3d.grid(nx=count, px=pitch), rx=90, y=(d-2*beam_d)/2, z=h-deck_t-rib_h+2)
    s3d.join(deck, beam, other, ribs)
    s3d.material(deck, "painted_metal", color="#858889")
    return s3d.group("top_shelf", deck)


def end_frame(w=126, d=1982, h=3005, channel_d=84, t=16, foot_d=220, foot_t=16, rail_w=31, rail_h=32, rail_y=916, low=214, middle=1511, high=2793, diag_low=398, diag_high=1400):
    profile = s3d.poly([(-w/2,-channel_d/2),(-w/2,channel_d/2),(w/2,channel_d/2),(w/2,-channel_d/2),(w/2-t,-channel_d/2),(w/2-t,channel_d/2-t),(-w/2+t,channel_d/2-t),(-w/2+t,-channel_d/2)])
    post = s3d.at(s3d.extrude("upright", profile, h=h), y=(d-channel_d)/2)
    second = s3d.transform(s3d.copy(post), mirror="y")
    feet = []
    for sign in [-1,1]:
        feet.append(s3d.at(s3d.box("foot", w=w, d=foot_d, h=foot_t), y=sign*(d/2-foot_d/2)))
    rails = []
    for height in [low,middle,high]:
        rails.append(s3d.at(s3d.box("rail", w=rail_w, d=2*rail_y, h=rail_h), z=height-rail_h/2))
    brace = s3d.wire("diagonal", path=[(0,-rail_y,diag_low),(0,rail_y,diag_high)], d=rail_w)
    brace2 = s3d.wire("diagonal", path=[(0,-rail_y,h-diag_low),(0,rail_y,h-diag_high)], d=rail_w)
    result = s3d.group("end_frame", post, second, feet, rails, brace, brace2)
    s3d.material(result, "steel", color="#858889")
    return result
