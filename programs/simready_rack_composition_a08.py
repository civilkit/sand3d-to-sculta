# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-rack_composition_a08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "rack_composition_a08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/rack_composition_a08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slab_rack():
    """The whole slab_rack: its base and the parts on it, in the world, in millimetres."""
    rack_frame_placed = s3d.at(rack_frame(), x=-9, y=-7)
    bottom_shelf_placed = s3d.at(bottom_shelf(), x=-9, y=-7, z=130)
    middle_shelf_placed = s3d.at(middle_shelf(), x=-9, y=-7, z=1070)
    upper_shelf_placed = s3d.at(upper_shelf(), x=-9, y=-7, z=2011)
    top_shelf_placed = s3d.at(top_shelf(), x=-9, y=-7, z=2902)
    return s3d.assembly("slab_rack", rack_frame_placed, bottom_shelf_placed, middle_shelf_placed, upper_shelf_placed, top_shelf_placed)


def rack_frame(w=1269, d=2472, h=3112, post=32, depth=44, t=4, brace=24):
    solids=[]
    for x,y in [(-612,-1189),(574,-1210),(-570,1206),(616,1185)]:
        p=s3d.extrude('channel',s3d.poly([(-post/2,-depth/2),(post/2,-depth/2),(post/2,-depth/2+t),(-post/2+t,-depth/2+t),(-post/2+t,depth/2-t),(post/2,depth/2-t),(post/2,depth/2),(-post/2,depth/2)]),h)
        solids.append(s3d.at(p,x=x,y=y))
    for y in [-1190,1205]:
        for z in [150,1091,2031]:
            solids.append(s3d.at(s3d.box('end_tie',w-post,brace,brace),y=y,z=z))
        for lo,hi in [(330,1030),(1160,1900),(2160,2890)]:
            path=[(-w/2+post,y,hi),(w/2-post,y,lo)]
            solids.append(s3d.wire('diagonal',path,d=brace))
    for ob in solids:
        s3d.material(ob,'painted_metal',color='#66716e')
    return s3d.group('rack_frame',*solids)


def bottom_shelf(w=1221,d=2400,h=88,t=12,rail=30):
    solid=s3d.at(s3d.box('deck',w=w,d=d,h=t),z=h-t)
    edges=s3d.at(s3d.box('edge',w=rail,d=d,h=h),on=s3d.grid(nx=2,px=w-rail))
    cross=s3d.at(s3d.box('cross',w=w,d=rail,h=h/2),on=s3d.grid(nx=1,ny=4,py=(d-rail)/3),z=h/2)
    solid=s3d.join(solid,edges,cross)
    s3d.material(solid,'painted_metal',color='#88918c')
    slab_pallet_placed=s3d.at(slab_pallet(),y=-601,z=h)
    timber_pallet_placed=s3d.at(timber_pallet(),y=597,z=h)
    return s3d.group('bottom_shelf',solid,slab_pallet_placed,timber_pallet_placed)


def slab_pallet(w=1199,d=1000,h=120,t=20,runner=81):
    feet=s3d.at(s3d.box('blocks',w=runner,d=110,h=h-t),on=s3d.grid(nx=3,ny=3,px=(w-runner)/2,py=(d-110)/2))
    slats=s3d.at(s3d.box('slats',w=w,d=100,h=t+1),on=s3d.grid(nx=1,ny=8,py=(d-100)/7),z=h-t-1)
    rails=s3d.at(s3d.box('runners',w=runner,d=d,h=t),on=s3d.grid(nx=3,px=(w-runner)/2))
    solid=s3d.join(rails[0],rails[1:],slats,feet)
    s3d.material(solid,'pine',color='#a88b60')
    bottom_slab_stack_placed=s3d.at(bottom_slab_stack(),x=-3,y=4,z=h)
    return s3d.group('slab_pallet',solid,bottom_slab_stack_placed)


def bottom_slab_stack(w=1086,d=1003,h=554,cap=105,t=35):
    base=s3d.box('base_layers',w=w,d=d,h=cap)
    top=s3d.at(s3d.box('cap_layers',w=w,d=d,h=cap),z=h-cap)
    mid=s3d.at(s3d.box('offset_layers',w=w*0.96,d=d*0.97,h=cap),x=-t/2,z=h/2,ry=16)
    flank=s3d.extrude('angular_layers',s3d.poly([(-w/2+t/4,cap-1),(w/2-t/4,cap-1),(-w/2+t/4,h-cap+1)]),h=d*0.95)
    flank=s3d.at(flank,rx=90,y=d*0.475)
    solid=s3d.join(base,top,mid,flank)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('bottom_slab_stack',solid)


def timber_pallet(w=1199,d=1000,h=120,t=20,runner=81):
    feet=s3d.at(s3d.box('blocks',w=runner,d=110,h=h-t),on=s3d.grid(nx=3,ny=3,px=(w-runner)/2,py=(d-110)/2))
    slats=s3d.at(s3d.box('slats',w=w,d=100,h=t+1),on=s3d.grid(nx=1,ny=8,py=(d-100)/7),z=h-t-1)
    rails=s3d.at(s3d.box('runners',w=runner,d=d,h=t),on=s3d.grid(nx=3,px=(w-runner)/2))
    solid=s3d.join(rails[0],rails[1:],slats,feet)
    s3d.material(solid,'pine',color='#a88b60')
    bottom_offcut_stack_placed=s3d.at(bottom_offcut_stack(),x=4,z=h)
    return s3d.group('timber_pallet',solid,bottom_offcut_stack_placed)


def bottom_offcut_stack(w=1099,d=1020,h=534,cap=100):
    base=s3d.box('base_slabs',w=w,d=d,h=cap)
    top=s3d.at(s3d.box('cap_slabs',w=w,d=d,h=cap),z=h-cap)
    ramp=s3d.extrude('sloping_offcuts',s3d.poly([(-w/2,cap-1),(w/2,cap-1),(-w/4,h-cap+1)]),h=d*0.95)
    ramp=s3d.at(ramp,rx=90,y=d*0.475)
    solid=s3d.join(base,top,ramp)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('bottom_offcut_stack',solid)


def middle_shelf(w=1221,d=2400,h=88,t=12,rail=30):
    solid=s3d.at(s3d.box('deck',w=w,d=d,h=t),z=h-t)
    edges=s3d.at(s3d.box('edge',w=rail,d=d,h=h),on=s3d.grid(nx=2,px=w-rail))
    cross=s3d.at(s3d.box('cross',w=w,d=rail,h=h/2),on=s3d.grid(nx=1,ny=4,py=(d-rail)/3),z=h/2)
    solid=s3d.join(solid,edges,cross)
    s3d.material(solid,'painted_metal',color='#88918c')
    tall_slab_stack_placed=s3d.at(tall_slab_stack(),x=-1,y=-421,z=h)
    short_slab_stack_placed=s3d.at(short_slab_stack(),x=-5,y=775,z=h)
    return s3d.group('middle_shelf',solid,tall_slab_stack_placed,short_slab_stack_placed)


def tall_slab_stack(w=915,d=1587,h=838, wide=890, short=670, long=890):
    a=s3d.at(s3d.box('broad_pile',w=wide,d=short,h=h),x=11,y=-451)
    b=s3d.at(s3d.box('long_pile',w=short,d=long,h=h),x=45,y=351)
    s3d.material(a,'pine',color='#b49a76')
    s3d.material(b,'pine',color='#b49a76')
    return s3d.group('tall_slab_stack',a,b)


def short_slab_stack(w=890,d=676,h=318,step=12):
    base=s3d.box('lower_layers',w=w,d=d,h=h/2+1)
    top=s3d.at(s3d.box('upper_layers',w=w-step,d=d-step,h=h/2),x=step/2,z=h/2)
    solid=s3d.join(base,top)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('short_slab_stack',solid)


def upper_shelf(w=1221,d=2400,h=88,t=12,rail=30):
    solid=s3d.at(s3d.box('deck',w=w,d=d,h=t),z=h-t)
    edges=s3d.at(s3d.box('edge',w=rail,d=d,h=h),on=s3d.grid(nx=2,px=w-rail))
    cross=s3d.at(s3d.box('cross',w=w,d=rail,h=h/2),on=s3d.grid(nx=1,ny=4,py=(d-rail)/3),z=h/2)
    solid=s3d.join(solid,edges,cross)
    s3d.material(solid,'painted_metal',color='#88918c')
    upper_small_stack_placed=s3d.at(upper_small_stack(),x=-21,y=-783,z=h)
    upper_broad_stack_placed=s3d.at(upper_broad_stack(),x=111,y=705,z=h)
    return s3d.group('upper_shelf',solid,upper_small_stack_placed,upper_broad_stack_placed)


def upper_small_stack(w=896,d=680,h=102,step=12):
    base=s3d.box('lower_layers',w=w,d=d,h=h/2+1)
    top=s3d.at(s3d.box('upper_layers',w=w-step,d=d-step,h=h/2),x=step/2,z=h/2)
    solid=s3d.at(s3d.join(base,top),x=9,y=-52)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('upper_small_stack',solid)


def upper_broad_stack(w=894,d=678,h=324,step=12):
    base=s3d.box('lower_layers',w=w,d=d,h=h/2+1)
    top=s3d.at(s3d.box('upper_layers',w=w-step,d=d-step,h=h/2),x=step/2,z=h/2)
    solid=s3d.join(base,top)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('upper_broad_stack',solid)


def top_shelf(w=1221,d=2400,h=88,t=12,rail=30):
    solid=s3d.at(s3d.box('deck',w=w,d=d,h=t),z=h-t)
    edges=s3d.at(s3d.box('edge',w=rail,d=d,h=h),on=s3d.grid(nx=2,px=w-rail))
    cross=s3d.at(s3d.box('cross',w=w,d=rail,h=h/2),on=s3d.grid(nx=1,ny=4,py=(d-rail)/3),z=h/2)
    solid=s3d.join(solid,edges,cross)
    s3d.material(solid,'painted_metal',color='#88918c')
    top_long_stack_placed=s3d.at(top_long_stack(),x=203,y=-748,z=h)
    top_wide_stack_placed=s3d.at(top_wide_stack(),x=17,y=741,z=h)
    return s3d.group('top_shelf',solid,top_long_stack_placed,top_wide_stack_placed)


def top_long_stack(w=668,d=891,h=112):
    solid=s3d.box('top_long_stack',w=w,d=d,h=h)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('top_long_stack',solid)


def top_wide_stack(w=901,d=679,h=116):
    solid=s3d.box('top_wide_stack',w=w,d=d,h=h)
    s3d.material(solid,'pine',color='#b49a76')
    return s3d.group('top_wide_stack',solid)
