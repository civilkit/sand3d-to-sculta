# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-rack_composition_l04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "rack_composition_l04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/rack_composition_l04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bin_rack():
    frame = s3d.at(rack_frame(), z=5)
    brace = s3d.at(end_bracing(), x=1523, z=55)
    twin = s3d.transform(s3d.copy(brace), mirror="x")
    bottom = s3d.at(bottom_bins(), y=15, z=622)
    lower = s3d.at(lower_bins(), x=10, y=15, z=1222)
    upper = s3d.at(upper_bins(), y=15, z=1822)
    top = s3d.at(top_bins(), x=35, z=2422)
    return s3d.assembly("bin_rack", frame, brace, twin, bottom, lower, upper, top)


def rack_frame(w=3095, d=606, h=2480, post=48, beam_h=80, shelf_t=5, pitch=599, first=614):
    upright = s3d.extrude("angle_post", s3d.poly(pts=[(-post/2,-post/2),(post/2,-post/2),(post/2,-post/2+shelf_t),(-post/2+shelf_t,-post/2+shelf_t),(-post/2+shelf_t,post/2),(-post/2,post/2)]), h=h)
    posts = s3d.at(upright, on=s3d.grid(nx=2, ny=2, px=3046, py=550))
    solids = [posts]
    for i in range(4):
        z = first+i*pitch
        deck = s3d.at(s3d.box("shelf", w=w, d=d, h=shelf_t), z=z-shelf_t)
        beams = s3d.at(s3d.box("shelf_rail", w=w, d=post, h=beam_h), on=s3d.grid(nx=1, ny=2, py=d-post), z=z-beam_h)
        solids.extend([deck, beams])
    result = s3d.group("rack_frame", *solids)
    s3d.material(result, kind="painted_metal", color="#656d70")
    return result


def end_bracing(w=24, d=525, h=2370, tie=24):
    solids=[]
    for z in (tie, h/2, h):
        solids.append(s3d.at(s3d.box("end_tie", w=w, d=d, h=tie), z=z-tie/2))
    diagonal=s3d.wire("diagonal", path=[(0,-d/2,tie),(0,d/2,h/2-tie)], d=w)
    solids.append(diagonal)
    result=s3d.group("end_bracing", *solids)
    s3d.material(result, kind="painted_metal", color="#656d70")
    return result


def bottom_bins(w=610, d=505, h=300, t=5, centers=(-1070,-359,424,1131), box_w=280, box_d=280, box_h=180):
    solids=[]
    for x in centers:
        solids.append(s3d.at(bin_shell(w=w,d=d,h=h,t=t), x=x))
    for x in (centers[0]-w/4,centers[0]+w/4):
        solids.append(s3d.at(carton(w=box_w,d=box_d,h=box_h),x=x,y=15,z=t))
    for x, height in ((centers[1]-w/3,box_h*1.5),(centers[1],box_h*2),(centers[1]+w/3,box_h*1.6)):
        solids.append(s3d.at(carton(w=180,d=box_d,h=height),x=x,y=15,z=t))
    solids.append(s3d.at(carton(w=208,d=280,h=240),x=395,y=9,z=t))
    return s3d.group("bottom_bins", *solids)


def bin_shell(w, d, h, t):
    floor=s3d.box("bin_floor", w=w,d=d,h=t)
    back=s3d.at(s3d.box("bin_back",w=w,d=t,h=h),y=(d-t)/2)
    front=s3d.at(s3d.box("bin_lip",w=w,d=t,h=h*0.46),y=-(d-t)/2)
    side=s3d.extrude("bin_side", s3d.poly(pts=[(-d/2,0),(d/2,0),(d/2,h),(-d/2,h*0.46)]), h=t)
    side=s3d.at(side,rx=90,rz=90,x=-w/2)
    other=s3d.at(s3d.copy(side),x=w/2-t)
    s3d.join(floor,back,front,side,other)
    s3d.material(floor,kind="plastic",color="#697c87")
    return floor


def lower_bins(w=610,d=505,h=300,t=5,centers=(-1029,-342,386,1142), small=180, carton_d=280):
    solids=[]
    for x in centers:
        solids.append(s3d.at(bin_shell(w=w,d=d,h=h,t=t),x=x))
    solids.append(s3d.at(carton(w=small,d=small,h=small),x=-912,y=133,z=100))
    for x in (220,505):
        solids.append(s3d.at(carton(w=260,d=carton_d,h=210),x=x,y=45,z=t))
    solids.append(s3d.at(carton(w=310,d=carton_d,h=180),x=1000,y=0,z=t))
    solids.append(s3d.at(carton(w=240,d=310,h=230),x=1305,y=-35,z=t))
    return s3d.group("lower_bins",*solids)


def upper_bins(w=610,d=505,h=300,t=5,centers=(-1095,-332,521,1154), large_w=280,large_d=206,large_h=290,small=180):
    solids=[]
    for x in centers:
        solids.append(s3d.at(bin_shell(w=w,d=d,h=h,t=t),x=x))
    for y in (-127,94):
        solids.append(s3d.at(carton(w=large_w,d=large_d,h=large_h),x=-1045,y=y,z=t))
        solids.append(s3d.at(carton(w=small,d=small,h=small),x=-925,y=y,z=t))
    solids.append(s3d.at(carton(w=230,d=300,h=280),x=-272,y=9,z=t,rz=-10))
    solids.append(s3d.at(carton(w=70,d=300,h=270),x=-465,y=9,z=t,rz=-10))
    for x in (990,1264):
        solids.append(s3d.at(carton(w=270,d=315,h=160),x=x,y=18,z=t))
    return s3d.group("upper_bins",*solids)


def carton(w,d,h):
    ob=s3d.box("carton",w=w,d=d,h=h)
    s3d.material(ob,kind="plastic",color="#9b927c")
    return ob


def top_bins(w=610,d=505,h=300,t=5,centers=(-1044,-321,453,1120)):
    solids=[]
    for x in centers:
        solids.append(s3d.at(bin_shell(w=w,d=d,h=h,t=t),x=x))
        solids.append(s3d.at(carton(w=310,d=315,h=320),x=x+w/9,y=35,z=t))
        solids.append(s3d.at(carton(w=180,d=180,h=220),x=x-w/3,y=100,z=t))
    return s3d.group("top_bins",*solids)
