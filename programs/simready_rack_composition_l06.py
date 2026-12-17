# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-rack_composition_l06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "rack_composition_l06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/rack_composition_l06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def storage_rack():
    frame = s3d.at(rack_frame(), z=0)
    return s3d.assembly('storage_rack', frame)


def rack_frame(w=3100, d=1210, h=2490, post=50, wall=16, deck=12, rail_h=82, first=614, pitch=600):
    posts = s3d.at(s3d.box('upright', w=post, d=post, h=h), on=s3d.grid(nx=2, ny=2, px=w-post, py=d-post))
    s3d.material(posts, 'painted_metal', color='#656b68')
    solids = [posts]
    for i in range(4):
        z = first+i*pitch
        plate = s3d.at(s3d.box('shelf', w=w-post, d=d-wall, h=deck), z=z)
        rails = s3d.at(s3d.box('long_rail', w=w, d=post, h=rail_h), on=s3d.grid(nx=1, ny=2, py=d-post), z=z-rail_h+deck)
        s3d.material(plate, 'steel', color='#888d89')
        s3d.material(rails, 'painted_metal', color='#656b68')
        solids.extend([plate, rails])
    for z in (88,1239,2439):
        bars = s3d.at(s3d.box('end_tie', w=wall, d=d-post, h=wall), on=s3d.grid(nx=2, px=w-post), z=z)
        s3d.material(bars, 'steel', color='#656b68')
        solids.append(bars)
    brace = s3d.wire('diagonal', path=[(0,-(d-post)/2,130),(0,(d-post)/2,1200)], d=wall)
    brace = s3d.at(brace, x=-(w-post)/2)
    twin = s3d.transform(s3d.copy(brace), mirror='x')
    s3d.material(brace, 'steel', color='#656b68')
    s3d.material(twin, 'steel', color='#656b68')
    bottom = s3d.at(bottom_bins(), z=first)
    second = s3d.at(second_bins(), z=first+pitch)
    third = s3d.at(third_bins(), z=first+2*pitch)
    top = s3d.at(top_bins(), z=first+3*pitch)
    return s3d.group('rack_frame', *solids, brace, twin, bottom, second, third, top)


def bottom_bins(w=612, d=510, h=306, t=8):
    bins=[]
    for row, xs in enumerate(((-1127,-379,526),(-1124,-342,405,1149))):
        for i,x in enumerate(xs):
            style=((0,1,0),(3,3,0,1))[row][i]
            ob=bin_shape(w=w,d=d,h=h,t=t,style=style)
            bins.append(s3d.at(ob,x=x,y=(2*row-1)*260,rz=row*180))
    return s3d.group('bottom_bins',*bins)


def bin_shape(w, d, h, t, style):
    base=s3d.box('bin_floor',w=w,d=d,h=t)
    front=s3d.at(s3d.box('low_front',w=w,d=t,h=h*0.46),y=-(d-t)/2)
    back=s3d.at(s3d.box('high_back',w=w,d=t,h=h),y=(d-t)/2)
    profile=s3d.poly([(-d/2,0),(d/2,0),(d/2,h),(d/5,h),(-d/2,h*0.46)])
    side=s3d.extrude('sloped_side',profile,h=t)
    side=s3d.at(side,x=-w/2,rz=90,rx=90)
    other=s3d.transform(s3d.copy(side),x=w-t)
    body=s3d.join(base,front,back,side,other)
    s3d.material(body,'painted_metal',color='#838b86')
    contents=bin_contents(w=w,d=d,h=h,t=t,style=style)
    return s3d.join(body,contents)


def second_bins(w=612,d=510,h=306,t=8):
    bins=[]
    for row,xs in enumerate(((-1077,-331,413,1101),(-1094,-342,413,1152))):
        for i,x in enumerate(xs):
            style=((1,4,2,2),(3,2,0,3))[row][i]
            ob=bin_shape(w=w,d=d,h=h,t=t,style=style)
            bins.append(s3d.at(ob,x=x,y=(2*row-1)*270,rz=row*180))
    return s3d.group('second_bins',*bins)


def bin_contents(w,d,h,t,style):
    if style==4:
        return s3d.box('empty_floor',w=w-t,d=d-t,h=t)
    if style==3 or style==1:
        return inclined_contents(w=w,d=d,h=h,t=t,style=style)
    if style==2:
        a=s3d.at(s3d.box('large_parcel',w=w*0.46,d=d*0.84,h=h*0.62),x=-w/5,z=t/2)
        b=s3d.at(s3d.box('small_cube',w=h*0.59,d=h*0.59,h=h*0.85),on=s3d.grid(nx=1,ny=2,py=d*0.46),x=w/4,z=t/2)
        return s3d.join(a,b)
    a=s3d.at(s3d.box('carton',w=w*0.42,d=d*0.51,h=h*0.85),x=w/4,y=d/10,z=t/2)
    b=s3d.at(s3d.box('parcel',w=w*0.34,d=d*0.55,h=h*0.62),x=-w/4,y=0,z=t/2)
    return s3d.join(a,b)


def inclined_contents(w,d,h,t,style):
    base=s3d.at(s3d.box('wide_carton',w=w*0.80,d=d*0.70,h=h*0.60),y=d/10,z=t/2)
    if style==3:
        cap=s3d.at(s3d.box('angled_parcel',w=w*0.46,d=d*0.55,h=h*0.25),x=-w/10,y=d/10,z=h*0.60,rz=15)
    else:
        cap=s3d.at(s3d.box('top_parcel',w=w*0.40,d=d*0.45,h=h*0.30),x=-w/5,y=d/10,z=h*0.60)
    return s3d.join(base,cap)


def third_bins(w=616,d=510,h=306,t=8):
    bins=[]
    for row,xs in enumerate(((-993,-276,442,1157),(-1004,-280,449,1157))):
        for i,x in enumerate(xs):
            style=((0,0,2,4),(0,1,0,2))[row][i]
            ob=bin_shape(w=w,d=d,h=h,t=t,style=style)
            bins.append(s3d.at(ob,x=x,y=(2*row-1)*265,rz=row*180))
    return s3d.group('third_bins',*bins)


def top_bins(w=614,d=510,h=306,t=8):
    bins=[]
    for row,xs in enumerate(((-1062,-323,391,1150),(-1012,-278,435,1129))):
        for i,x in enumerate(xs):
            style=((0,0,1,0),(2,0,3,2))[row][i]
            ob=bin_shape(w=w,d=d,h=h,t=t,style=style)
            bins.append(s3d.at(ob,x=x,y=(2*row-1)*280,rz=row*180))
    return s3d.group('top_bins',*bins)
