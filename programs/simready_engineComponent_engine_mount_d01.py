# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-engineComponent_engine_mount_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "engineComponent_engine_mount_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/engineComponent_engine_mount_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mount():
    a = s3d.at(housing(), x=-2, y=1, z=57)
    b = s3d.at(lower_barrel(), x=-2, y=1, z=36)
    c = s3d.at(top_block(), x=-2, y=1, z=100.5)
    d = s3d.at(long_arm(), x=-55, y=-18, z=17.5)
    e = s3d.at(wide_arm(), x=50, y=-19, z=17.5)
    f = s3d.at(short_arm(), x=-18, y=40, z=40)
    return s3d.assembly('mount', a,b,c,d,e,f)


def housing(r=30, flange=37, h=53, rim=26, recess=21, t=2):
    p = [(0,0),(r,0),(r,14),(flange-t,15),(flange,17),(flange,20),(flange-t,22),(r+t,21),(r,23),(r,46),(r-t,49),(rim,50),(rim,h),(recess,h),(recess,45),(0,45)]
    a = s3d.revolve('housing', s3d.poly(p))
    s3d.material(a, 'painted_metal', color='#555957', roughness=0.55)
    return s3d.group('housing',a)


def lower_barrel(d=64,h=35,t=2,foot=25):
    r=d/2
    a=s3d.revolve('lower_barrel',s3d.poly([(0,t*2),(foot-t,t*2),(foot-t,0),(foot,0),(foot+t,t*2),(r-t,t*2),(r,t*5),(r,h),(0,h)]))
    s3d.material(a,'painted_metal',color='#555957')
    return s3d.group('lower_barrel',a)


def top_block(w=22,d=22,h=20,angle=22):
    a=s3d.box('block',w=w,d=d,h=h)
    s3d.chamfer(a,d=0.6,edges='all')
    a=s3d.at(a,rz=angle)
    s3d.material(a,'steel',color='#777b79')
    b=s3d.at(upper_stud(),z=16)
    return s3d.group('top_block',a,b)


def upper_stud(d=10,h=33,r=3):
    a=s3d.cylinder('stud',d=d,h=h)
    s3d.fillet(a,r=r,edges='top')
    s3d.material(a,'steel',color='#858987')
    return s3d.group('upper_stud',a)


def long_arm(length=65,width=27,rise=32,wall=16,t=2,angle=111,tilt=0):
    a=channel(length=length,width=width,rise=rise,wall=wall,t=t)
    a=s3d.at(a,rx=90,ry=tilt,rz=angle,x=-26,y=-12,z=2)
    s3d.material(a,'painted_metal',color='#555957')
    b=s3d.at(long_tip_stud(),x=-26,y=-12,z=-17.5)
    return s3d.group('long_arm',a,b)


def channel(length,width,rise,wall,t):
    outer=s3d.loft('channel',s3d.station(z=0,w=width,d=t,y=t/2,n=40),s3d.station(z=length*0.15,w=width,d=wall,y=wall/2,n=40),s3d.station(z=length*0.78,w=width+10,d=wall,y=rise+wall/2,n=40),s3d.station(z=length,w=width+10,d=wall,y=rise+wall/2,n=40))
    inner=s3d.loft('recess',s3d.station(z=0,w=width-2*t,d=wall*3,y=wall*1.5+t,n=40),s3d.station(z=length*0.15,w=width-2*t,d=wall*3,y=wall*1.5+t,n=40),s3d.station(z=length*0.78,w=width+10-2*t,d=wall*3,y=rise+wall*1.5+t,n=40),s3d.station(z=length,w=width+10-2*t,d=wall*3,y=rise+wall*1.5+t,n=40))
    a=s3d.cut(outer,inner)
    tip=s3d.at(s3d.extrude('rounded_tip',s3d.ellipse(w=width,d=width/2),h=t),rx=90,y=t/2)
    return s3d.join(a,tip)


def long_tip_stud(d=8,h=22,head=13,t=2):
    a=s3d.cylinder('stud',d=d,h=h)
    b=s3d.at(s3d.cylinder('head',d=head,h=t),z=h-t)
    a=s3d.join(a,b)
    s3d.material(a,'steel',color='#858987')
    return s3d.group('long_tip_stud',a)


def wide_arm(length=65,width=27,rise=32,wall=16,t=2,angle=-113,tilt=0):
    a=channel(length=length,width=width,rise=rise,wall=wall,t=t)
    a=s3d.at(a,rx=90,ry=tilt,rz=angle,x=26,y=-14,z=2)
    s3d.material(a,'painted_metal',color='#555957')
    b=s3d.at(wide_tip_stud(),x=26,y=-14,z=-17.5)
    return s3d.group('wide_arm',a,b)


def wide_tip_stud(d=8,h=22,head=13,t=2):
    a=s3d.cylinder('stud',d=d,h=h)
    b=s3d.at(s3d.cylinder('head',d=head,h=t),z=h-t)
    a=s3d.join(a,b)
    s3d.material(a,'steel',color='#858987')
    return s3d.group('wide_tip_stud',a)


def short_arm(length=38,width=24,rise=10,wall=12,t=2,angle=25,tilt=0):
    a=channel(length=length,width=width,rise=rise,wall=wall,t=t)
    a=s3d.at(a,rx=90,ry=tilt,rz=angle,x=-9,y=15,z=0)
    s3d.material(a,'painted_metal',color='#555957')
    b=s3d.at(short_tip_stud(),x=-9,y=15,z=-18)
    return s3d.group('short_arm',a,b)


def short_tip_stud(d=8,h=22,head=13,t=2):
    a=s3d.cylinder('stud',d=d,h=h)
    b=s3d.at(s3d.cylinder('head',d=head,h=t),z=h-t)
    a=s3d.join(a,b)
    s3d.material(a,'steel',color='#858987')
    return s3d.group('short_tip_stud',a)
