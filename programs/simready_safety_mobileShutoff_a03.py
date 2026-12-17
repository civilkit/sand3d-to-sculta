# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-safety_mobileShutoff_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "safety_mobileShutoff_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/safety_mobileShutoff_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def accordion_barrier():
    frames = s3d.at(folding_frames(), x=321, y=77)
    start = s3d.at(end_stand(), x=-1396, y=82, z=-5.9)
    end = s3d.at(terminal_stand(), x=2022, y=84.2, z=-5.9)
    return s3d.assembly('accordion_barrier', frames, start, end)


def folding_frames(h=700, t=12, post=30, brace=55):
    troughs = [(-1756,63),(-1281,58),(-766,85),(-216,63),(329,63),(857,53),(1332,103),(1749,68)]
    crests = [(-1536,-92),(-1018,-67),(-496,-17),(57,-37),(591,-67),(1109,-87),(1546,-92)]
    panels = []
    for i, (a,b,c) in enumerate(zip(troughs, crests, troughs[1:])):
        panels.append(placed_panel(a=a, b=b, h=h, t=t, post=post, brace=brace, reverse=False))
        panels.append(placed_panel(a=b, b=c, h=h, t=t, post=post, brace=brace, reverse=True))
    return s3d.group('folding_frames', panels)


def placed_panel(a, b, h, t, post, brace, reverse):
    length = math.hypot(b[0]-a[0], b[1]-a[1])
    angle = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0]))
    panel = braced_panel(length=length, h=h, t=t, post=post, brace=brace, reverse=reverse)
    return s3d.at(panel, x=(a[0]+b[0])/2, y=(a[1]+b[1])/2, rz=angle)


def braced_panel(length, h, t, post, brace, reverse):
    shape = s3d.box('frame', w=length, d=t, h=h)
    for bottom, top in [(h/14,h*5/14),(h*8/14,h*12/14)]:
        lo = -length/2+post/2
        hi = length/2-post/2
        gap = brace/2
        pts1 = [(lo,bottom+gap),(lo,top),(hi-gap,top)]
        pts2 = [(lo+gap,bottom),(hi,bottom),(hi,top-gap)]
        if reverse:
            pts1 = [(-x,z) for x,z in pts1]
            pts2 = [(-x,z) for x,z in pts2]
        for pts in [pts1,pts2]:
            tool = s3d.extrude('opening', s3d.poly(pts), h=t*2, both=True)
            tool = s3d.at(tool, rx=90)
            shape = s3d.cut(shape, tool)
    s3d.material(shape, kind='painted_metal', color='#707873')
    return shape


def end_stand(w=315, d=340, h=806.3, t=16):
    upright = s3d.at(s3d.box('terminal_post', w=t, d=t, h=h), x=-39, y=58)
    top = s3d.wire('top_loop', path=[(-39,58,h-t),(-30,35,h),(135,-95,h),(142,-100,h-t)], d=t)
    toe = s3d.wire('foot', path=[(-w/2,d/2, t),(142,-d/2,t)], d=t)
    brace = s3d.wire('foot_brace', path=[(-w/2,d/2,t),(-39,58,h/4),(142,-d/2,t)], d=t)
    pieces = s3d.group('end_stand', upright, top, toe, brace)
    s3d.material(pieces, kind='painted_metal', color='#707873')
    return pieces


def terminal_stand(w=315, d=368.7, h=806.3, t=16):
    upright = s3d.at(s3d.box('terminal_post', w=t, d=t, h=h), x=48, y=61)
    top = s3d.wire('top_loop', path=[(48,61,h-t),(40,40,h),(-150,-99,h),(-155,-100,h-t)], d=t)
    toe = s3d.wire('foot', path=[(w/2,d/2,t),(-w/2,-d/2,t)], d=t)
    brace = s3d.wire('foot_brace', path=[(w/2,d/2,t),(48,61,h/4),(-w/2,-d/2,t)], d=t)
    pieces = s3d.group('terminal_stand', upright, top, toe, brace)
    s3d.material(pieces, kind='painted_metal', color='#707873')
    return pieces
