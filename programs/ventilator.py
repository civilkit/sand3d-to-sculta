import sand3d as s3d


def ventilator():
    body = s3d.at(drum(), y=-6, z=45)
    return s3d.assembly('ventilator', body)


def drum(radius=156, rim=190, length=403, wall=2.5, flare=27):
    barrel=s3d.at(s3d.tube('barrel',d=radius*2,d_in=(radius-wall)*2,h=length-flare*2),rx=90,y=length/2-flare,z=rim)
    p=s3d.poly([(radius-wall,length/2-flare-1),s3d.spline([(radius-wall,length/2-flare),(radius+1,length/2-16),(radius+9,length/2-7),(rim-9,length/2-3),(rim-5,length/2-6)]),(rim-5,length/2-10),s3d.arc(center=(rim-wall,length/2-10),r=wall,start=180,end=0),(rim,length/2-6),s3d.spline([(rim,length/2-6),(rim-4,length/2-1),(rim-12,length/2),(radius+7,length/2-8),(radius,length/2-18),(radius,length/2-flare-1)])])
    lip=s3d.at(s3d.revolve('bell',p),rx=90,z=rim)
    twin=s3d.transform(s3d.copy(lip),mirror='y')
    s3d.join(barrel,lip,twin)
    s3d.material(barrel,'painted_metal',color='#dda51e')
    a=s3d.at(intake_guard(),y=-162,z=36)
    b=s3d.at(outlet_guard(),y=150,z=36)
    rotor=s3d.at(fan(),y=0,z=49)
    handle=s3d.at(carry_handle(),y=-9,z=341)
    stand=s3d.at(support(),y=-129,z=-45)
    stand2=s3d.at(support_frame(),y=131,z=-45)
    return s3d.group('drum_group',barrel,a,b,rotor,handle,stand,stand2)


def intake_guard(radius=154, wire=2, pitch=12.7, hub=27, spokes=8):
    rings=[]
    for i in range(11):
        r=hub+i*pitch
        ob=s3d.at(s3d.torus('guard_ring', d=2*r, d_wire=wire), rx=90, z=radius, y=(radius-r)/radius*3)
        s3d.material(ob,'steel',color='#454545')
        rings.append(ob)
    spoke=s3d.wire('radial_wire', path=[(hub,0,0),(radius,0,-3)], d=wire)
    bars=s3d.at(spoke,on=s3d.ring(n=spokes,r=0))
    bars=s3d.at(s3d.group('spokes',bars),rx=90,z=radius)
    s3d.material(bars,'steel',color='#454545')
    return s3d.group('intake_guard_group',*rings,bars)


def outlet_guard(radius=154, wire=2, pitch=12.7, hub=27, spokes=8):
    rings=[]
    for i in range(11):
        r=hub+i*pitch
        ob=s3d.at(s3d.torus('guard_ring', d=2*r, d_wire=wire), rx=90, z=radius, y=(radius-r)/radius*3)
        s3d.material(ob,'steel',color='#454545')
        rings.append(ob)
    spoke=s3d.wire('radial_wire', path=[(hub,0,0),(radius,0,-3)], d=wire)
    bars=s3d.at(spoke,on=s3d.ring(n=spokes,r=0))
    bars=s3d.at(s3d.group('spokes',bars),rx=90,z=radius)
    cap=s3d.at(s3d.cylinder('badge',d=hub*2,h=wire),rx=90,z=radius,y=wire)
    s3d.material(bars,'steel',color='#454545')
    s3d.material(cap,'plastic',color='#242424')
    return s3d.group('outlet_guard_group',*rings,bars,cap)


def fan(radius=141, motor_r=59, motor_l=220, fin_t=1.5, hub_d=54, shelf_l=170, brace_w=250, brace_d=25, brace_pitch=122, brace_z=41, brace_y=-29, shelf_w=110):
    motor=s3d.at(s3d.cylinder('motor',d=motor_r*2,h=motor_l),rx=90,y=77,z=radius)
    terminal=s3d.at(s3d.box('terminal',w=74,d=93,h=42),y=13,z=radius+57)
    s3d.join(motor,terminal)
    fin=s3d.box('cooling_fin',w=8,d=fin_t,h=shelf_l)
    fins=s3d.at(fin,on=s3d.ring(n=16,r=62))
    fins=s3d.at(s3d.group('fins',fins),rx=90,y=57,z=radius)
    hub=s3d.at(s3d.cylinder('hub',d=hub_d,h=76),rx=90,y=153,z=radius)
    rear=s3d.at(s3d.cylinder('rear_hub',d=hub_d,h=10),rx=90,y=-155,z=radius)
    bracket=s3d.at(s3d.tube('motor_band',d=140,d_in=134,h=40),rx=90,y=-116,z=radius)
    profile=s3d.stroke(s3d.spline([(-8,-9),(0,0),(8,4)]),t=1)
    blade=s3d.sweep('blade',profile,path=[(hub_d/2,0,0),(radius,0,0)],scale=5)
    blades=s3d.at(blade,on=s3d.ring(n=6,r=0,start=30))
    rotor=s3d.at(s3d.group('blades',blades),rx=90,y=120,z=radius)
    support=s3d.extrude('internal_brace',s3d.poly([(-brace_w/2,brace_z),(0,radius),(brace_w/2,brace_z),(brace_w/2,brace_z+fin_t),(0,radius+fin_t),(-brace_w/2,brace_z+fin_t)]),h=brace_d)
    supports=s3d.at(support,on=s3d.grid(nx=1,ny=2,py=brace_pitch),rx=90,y=brace_y)
    shelf=s3d.at(s3d.box('shelf',w=shelf_w,d=shelf_l,h=fin_t),y=brace_y,z=radius-shelf_w/3)
    s3d.material(motor,'painted_metal',color='#303030')
    s3d.material(fins,'painted_metal',color='#303030')
    s3d.material(hub,'plastic',color='#272727')
    s3d.material(rear,'plastic',color='#272727')
    s3d.material(bracket,'steel',color='#555555')
    s3d.material(supports,'steel',color='#555555')
    s3d.material(shelf,'steel',color='#555555')
    s3d.material(rotor,'aluminium',color='#a0a0a0')
    return s3d.group('fan_group',motor,fins,hub,rear,bracket,rotor,supports,shelf)


def carry_handle(w=54, d=270, h=78, grip_d=24, mount_d=70):
    mount=s3d.loft('mount',s3d.station(z=0,w=w,d=mount_d,n=4),s3d.station(z=h/2,w=w-2,d=mount_d-4,n=4),s3d.station(z=h-grip_d,w=w-8,d=mount_d-18,n=3))
    mount=s3d.at(mount,y=-d/2+39)
    mount2=s3d.loft('end_mount',s3d.station(z=0,w=38,d=44,n=4),s3d.station(z=h/2,w=32,d=36,n=3),s3d.station(z=h-grip_d,w=grip_d,d=grip_d,n=2))
    mount2=s3d.at(mount2,y=d/2-25)
    grip=s3d.wire('grip',path=s3d.spline([(0,-d/2+39,h-grip_d),(0,-d/2+65,h-grip_d/2),(0,0,h-grip_d/2),(0,d/2-45,h-grip_d/2-2),(0,d/2-25,h/2)]),d=grip_d)
    s3d.material(mount,'plastic',color='#292929')
    s3d.material(mount2,'plastic',color='#292929')
    s3d.material(grip,'rubber',color='#252525')
    return s3d.group('carry_handle_group',mount,mount2,grip)


def support(w=320, d=32, h=204, t=3, foot=25):
    p=s3d.poly([(-w/2,26),(-w/2,h),(-w/2+t,h),(-w/2+t,29),(-w/2+foot,29),(-48,68),(-48,64),(-w/2+foot,26)])
    side=s3d.at(s3d.extrude('cradle',p,h=d),rx=90,y=d/2)
    twin=s3d.transform(s3d.copy(side),mirror='x')
    feet=s3d.at(s3d.cylinder('foot',d=foot,h=26),on=s3d.grid(nx=2,px=w-foot*2))
    s3d.material(side,'painted_metal',color='#565656')
    s3d.material(twin,'painted_metal',color='#565656')
    s3d.material(feet,'rubber',color='#252525')
    return s3d.group('support_group',side,twin,feet)


def support_frame(w=320, d=32, h=204, t=3, foot=25):
    p=s3d.poly([(-w/2,26),(-w/2,h),(-w/2+t,h),(-w/2+t,29),(-w/2+foot,29),(-48,68),(-48,64),(-w/2+foot,26)])
    side=s3d.at(s3d.extrude('cradle',p,h=d),rx=90,y=d/2)
    twin=s3d.transform(s3d.copy(side),mirror='x')
    feet=s3d.at(s3d.cylinder('foot',d=foot,h=26),on=s3d.grid(nx=2,px=w-foot*2))
    s3d.material(side,'painted_metal',color='#565656')
    s3d.material(twin,'painted_metal',color='#565656')
    s3d.material(feet,'rubber',color='#252525')
    return s3d.group('support_frame_group',side,twin,feet)

