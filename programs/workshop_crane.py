import sand3d as s3d
 
 
def workshop_crane():
    frame = s3d.at(crane_frame(),x=-188,y=167,z=107)
    reach = s3d.at(reach_caster(),x=-720.5,y=930.5,z=31)
    reach_image = s3d.at(reach_caster(code='05',side=1),x=344.5,y=930.5,z=31)
    rear = s3d.at(rear_caster(),x=-532,y=-601.5,z=31)
    rear_image = s3d.at(rear_caster(code='01',side=1),x=156,y=-601.5,z=31)
    middle = s3d.at(intermediate_caster(),x=-448.5,y=-85.5,z=31)
    middle_image = s3d.at(intermediate_caster(code='03',side=1),x=72.5,y=-85.5,z=31)
    s3d.joint('joint_wheel_06_joint_00',reach,s3d.local(frame,x=-528,y=751,z=4),kind='continuous',axis='+Z')
    s3d.joint('joint_wheel_05_joint_00',reach_image,s3d.local(frame,x=528,y=751,z=4),kind='continuous',axis='+Z')
    s3d.joint('joint_wheel_02_joint_00',rear,s3d.local(frame,x=-344,y=-780,z=4),kind='continuous',axis='+Z')
    s3d.joint('joint_wheel_01_joint_00',rear_image,s3d.local(frame,x=344,y=-780,z=4),kind='continuous',axis='+Z')
    s3d.joint('joint_wheel_04_joint_00',middle,s3d.local(frame,x=-256,y=-266,z=1),kind='continuous',axis='+Z')
    s3d.joint('joint_wheel_03_joint_00',middle_image,s3d.local(frame,x=256,y=-266,z=1),kind='continuous',axis='+Z')
    boom = s3d.at(sliding_boom(),x=-188.5,y=224,z=1513)
    s3d.joint('joint_crane_01_joint_00',boom,s3d.local(frame,x=0,y=548,z=1447),kind='prismatic',axis='+Y',range=(0,672.2))
    return s3d.assembly('workshop_crane',frame,reach,reach_image,rear,rear_image,middle,middle_image,boom)
 
 
def crane_frame(w=1188,d=1660,h=1494,leg_w=100,rear_w=800,rear_y=-780,leg_y=30,leg_len=1620,spread=15,rail_x=340,upright_w=80,upright_y=-323,upright_top_y=-700,upright_h=1275,brace_w=12,brace_d=45,brace_x=210,beam_w=94,beam_d=1351,beam_y=-58,cyl_d=80,cyl_h=610,rod_d=38,rod_h=365,cyl_z=460,handle_d=26,handle_l=656):
    rail = s3d.at(s3d.box('floor_leg',w=leg_w,d=leg_len,h=leg_w),x=-rail_x,y=leg_y,z=leg_w/10,rz=spread)
    twin = s3d.transform(s3d.copy(rail),mirror='x')
    rear = s3d.at(s3d.box('rear_crossbar',w=rear_w,d=leg_w,h=leg_w),y=rear_y,z=leg_w/10)
    cross = s3d.at(s3d.box('base_crossmember',w=560,d=leg_w,h=leg_w),y=upright_y,z=leg_w/10)
    upright = s3d.loft('leaning_upright',s3d.station(z=leg_w,w=upright_w,d=upright_w,y=upright_y,n=4),s3d.station(z=upright_h,w=upright_w,d=upright_w,y=upright_top_y,n=4))
    brace = s3d.loft('slender_brace',s3d.station(z=leg_w,w=brace_w,d=brace_d,x=-brace_x,y=-rail_x*2,n=4),s3d.station(z=upright_h,w=brace_w,d=brace_d,x=-upright_w/2,y=upright_top_y,n=4))
    other = s3d.transform(s3d.copy(brace),mirror='x')
    housing = s3d.at(s3d.box('boom_housing',w=beam_w,d=beam_d,h=beam_w),y=beam_y,z=h-beam_w)
    cylinder = s3d.at(s3d.cylinder('hydraulic_cylinder',d=cyl_d,h=cyl_h),y=upright_y,z=cyl_z)
    rod = s3d.at(s3d.cylinder('piston_rod',d=rod_d,h=rod_h),y=upright_y,z=cyl_z+cyl_h-2)
    mount = s3d.at(s3d.box('cylinder_mount',w=cyl_d+leg_y,d=cyl_d,h=cyl_d/2),y=upright_y,z=cyl_z-cyl_d/4)
    pivot = s3d.at(s3d.box('upper_pivot',w=upright_w+rod_d,d=leg_w,h=beam_w),y=upright_top_y,z=upright_h-leg_w/10)
    pump = s3d.at(s3d.cylinder('pump',d=cyl_d/2,h=cyl_h/4),x=brace_d,y=upright_y+beam_w,z=cyl_z)
    handle = s3d.at(s3d.cylinder('pump_handle',d=handle_d,h=handle_l),x=-upright_w+leg_w/10,y=upright_y+beam_w,z=733,ry=90)
    root = s3d.group('crane_frame',rail,twin,rear,cross,upright,brace,other,housing,cylinder,rod,mount,pivot,pump,handle)
    s3d.material(root,kind='painted_metal',color='#b52b24')
    s3d.material(rod,kind='chrome')
    return root
 
 
def reach_caster(w=63,d=79,h=79,code='06',side=-1):
    solid = caster_fork(w=w,d=d,h=h)
    tire = s3d.at(reach_tire(),x=side*3.5,y=18,z=-33,rz=-side*15)
    part = s3d.group('reach_caster',solid,tire)
    s3d.joint('joint_tire_'+code+'_joint_00',tire,s3d.local(part,x=side*4,y=18,z=18,rx=-side*15,ry=-90),kind='continuous',axis='normal')
    return part
 
 
def caster_fork(w,d,h):
    cap = s3d.at(s3d.cylinder('swivel',d=w,h=12),y=-d/4,z=h-12)
    cheek = s3d.at(s3d.box('fork_cheek',w=6,d=d,h=h-10),x=-w/2+3)
    twin = s3d.transform(s3d.copy(cheek),mirror='x')
    fork = s3d.join(cap,cheek,twin)
    s3d.material(fork,kind='steel',color='#777b7d')
    return fork
 
 
def reach_tire(d=100,t=32):
    wheel = s3d.at(s3d.cylinder('wheel',d=d,h=t),x=-t/2,z=d/2,ry=90)
    s3d.material(wheel,kind='rubber',color='#292b2d')
    return s3d.group('reach_tire',wheel)
 
 
def rear_caster(w=56,d=75,h=79,code='02',side=-1):
    solid = caster_fork(w=w,d=d,h=h)
    tire = s3d.at(rear_tire(),x=0.5,y=21,z=-33)
    part = s3d.group('rear_caster',solid,tire)
    s3d.joint('joint_tire_'+code+'_joint_00',tire,s3d.local(part,x=0,y=21,z=18),kind='continuous',axis='-X')
    return part
 
 
def rear_tire(d=100,t=39):
    wheel = s3d.at(s3d.cylinder('wheel',d=d,h=t),x=-t/2,z=d/2,ry=90)
    s3d.material(wheel,kind='rubber',color='#292b2d')
    return s3d.group('rear_tire',wheel)
 
 
def intermediate_caster(w=63,d=79,h=76,code='04',side=-1):
    solid = caster_fork(w=w,d=d,h=h)
    tire = s3d.at(intermediate_tire(),x=side*3.5,y=18,z=-33,rz=-side*15)
    part = s3d.group('intermediate_caster',solid,tire)
    s3d.joint('joint_tire_'+code+'_joint_00',tire,s3d.local(part,x=side*4,y=18,z=18,rx=-side*15,ry=-90),kind='continuous',axis='normal')
    return part
 
 
def intermediate_tire(d=100,t=32):
    wheel = s3d.at(s3d.cylinder('wheel',d=d,h=t),x=-t/2,z=d/2,ry=90)
    s3d.material(wheel,kind='rubber',color='#292b2d')
    return s3d.group('intermediate_tire',wheel)
 
 
def sliding_boom(w=84,d=1120,h=74):
    solid = s3d.box('telescoping_beam',w=w,d=d,h=h)
    s3d.material(solid,kind='painted_metal',color='#b52b24')
    hook = s3d.at(hanging_hook(),x=1,y=481,z=-218)
    s3d.joint('joint_hook_01_joint_00',hook,s3d.local(solid,x=1,y=491,z=41),kind='revolute',axis='-X',range=(-100,0))
    return s3d.group('sliding_boom',solid,hook)
 
 
def hanging_hook(w=93,d=100,h=283,t=8):
    cheek = s3d.at(s3d.box('hanger_cheek',w=t,d=70,h=125),x=-w/2+t/2,y=10,z=h-125)
    twin = s3d.transform(s3d.copy(cheek),mirror='x')
    shank = s3d.at(s3d.cylinder('hook_shank',d=22,h=95),z=65)
    curl = s3d.wire('hook_curl',path=s3d.arc(center=(0,0),r=27,start=35,end=315),d=18)
    curl = s3d.at(curl,x=0,y=0,z=36,ry=90)
    solid = s3d.group('hook_steel',cheek,twin,shank,curl)
    s3d.material(solid,kind='steel',color='#656b70')
    latch = s3d.at(hook_latch(),x=-0.5,y=29,z=46)
    s3d.joint('joint_hook_02_joint_00',latch,s3d.local(solid,x=0,y=28,z=94),kind='revolute',axis='-X',range=(0,35))
    return s3d.group('hanging_hook',solid,latch)
 
 
def hook_latch(w=20,d=12,h=55):
    solid = s3d.box('safety_latch',w=w,d=d,h=h)
    s3d.material(solid,kind='steel',color='#94999c')
    return s3d.group('hook_latch',solid)
 
