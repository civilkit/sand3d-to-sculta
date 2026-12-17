# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_yellow_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_yellow_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_yellow_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def armchair():
    base=s3d.at(upholstered_base(),x=-15,y=-12,z=100)
    sides=s3d.at(enclosing_sides(),x=-15,y=-12,z=300)
    seat=s3d.at(seat_cushion(),x=-15,y=-12,z=280)
    back=s3d.at(raised_back(),x=-15,y=-12,z=380)
    feet=s3d.at(block_supports(),x=-15,y=-12,z=0)
    return s3d.assembly('armchair',base,sides,seat,back,feet)


def upholstered_base(w=900,d=875,h=220,top_w=870,top_d=850):
    ob=s3d.loft('base',s3d.station(z=0,w=w,d=d,n=12),s3d.station(z=h,w=top_w,d=top_d,n=8))
    ob=s3d.at(ob,rz=45)
    s3d.material(ob,'fabric',color='#77756d')
    return s3d.group('upholstered_base',ob)


def enclosing_sides(w=870,d=860,t=110,front_h=100,rear_h=190,inset=120):
    arm=s3d.loft('arm',s3d.station(z=0,w=t,d=d,x=-w/2+t/2,n=6),s3d.station(z=front_h,w=t,d=d-60,x=-w/2+t/2+35,y=30,n=5),s3d.station(z=rear_h,w=t,d=570,x=-w/2+t/2+inset,y=130,n=4))
    twin=s3d.loft('other_arm',s3d.station(z=0,w=t,d=d,x=w/2-t/2,n=6),s3d.station(z=front_h,w=t,d=d-60,x=w/2-t/2-35,y=30,n=5),s3d.station(z=rear_h,w=t,d=700,x=w/2-t/2-40,y=50,n=4))
    rear=s3d.loft('rear',s3d.station(z=0,w=w,d=t,y=d/2-t/2,n=6),s3d.station(z=rear_h,w=w-inset*2,d=t,y=d/2-t/2,n=5))
    ob=s3d.join(arm,twin,rear)
    ob=s3d.transform(ob,rz=45)
    s3d.material(ob,'fabric',color='#77756d')
    return s3d.group('enclosing_sides',ob)


def seat_cushion(w=820,d=820,h=130,r=50):
    ob=s3d.box('seat',w=w,d=d,h=h)
    s3d.fillet(ob,r=r)
    ob=s3d.at(ob,rz=45)
    s3d.material(ob,'fabric',color='#77756d')
    return s3d.group('seat_cushion',ob)


def raised_back(w=540,d=190,h=230,stem_w=270,stem_d=480,cx=40,cy=123,r=8,lower_d=440,lower_h=115):
    cross=s3d.at(s3d.box('cross',w=w,d=d,h=h),x=cx,y=cy)
    stem=s3d.at(s3d.box('stem',w=stem_w,d=stem_d,h=h),x=cx+w/2-stem_w/2,y=cy)
    lower=s3d.at(s3d.box('lower',w=w,d=lower_d,h=lower_h),x=cx,y=cy)
    ob=s3d.join(cross,stem,lower)
    s3d.fillet(ob,r=r)
    ob=s3d.transform(ob,rz=45)
    s3d.material(ob,'fabric',color='#77756d')
    return s3d.group('raised_back',ob)


def block_supports(w=900,d=900,board=110,t=20,post=36,h=100):
    runners=s3d.at(s3d.box('runner',w=w,d=board,h=t),on=s3d.grid(nx=1,ny=3,py=(d-board)/2))
    rails=s3d.at(s3d.box('rail',w=post,d=d,h=h-t),on=s3d.grid(nx=3,ny=1,px=(w-post)/2),z=t-1)
    ob=s3d.group('support_frame',runners,rails)
    ob=s3d.at(ob,rz=45)
    s3d.material(ob,'oak',color='#51483b')
    return s3d.group('block_supports',ob)
