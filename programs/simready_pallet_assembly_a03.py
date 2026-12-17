# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block_chair():
    base=s3d.at(pallet_base(),x=-16,y=-11)
    body=s3d.at(chair_body(),x=-13,y=-8,z=118)
    return s3d.assembly('block_chair',base,body)


def pallet_base(w=900,d=894,h=118,bottom=20,rail=42,plank=108,top=18,angle=45.8):
    runners=s3d.at(s3d.box('bottom_boards',w=w,d=118,h=bottom),on=s3d.grid(nx=1,ny=3,py=(d-118)/2))
    rails=s3d.at(s3d.box('support_rails',w=rail,d=d,h=h-bottom-top+2),on=s3d.grid(nx=3,px=(w-rail)/2),z=bottom-1)
    boards=s3d.at(s3d.box('deck_boards',w=plank,d=d,h=top),on=s3d.grid(nx=5,px=(w-plank)/4),z=h-top)
    solid=s3d.group('pallet',runners,rails,boards)
    s3d.material(solid,'pine',color='#a18b6c')
    return s3d.group('pallet_base',s3d.at(solid,rz=angle))


def chair_body(w=870,d=848,h=155,angle=45.8):
    solid=s3d.box('foundation',w=w,d=d,h=h)
    s3d.material(solid,'pine',color='#ad9574')
    solid=s3d.at(solid,rz=angle)
    arms=s3d.at(arm_blocks(),x=-11,y=2,z=h-1)
    back=s3d.at(stepped_back(),x=-22,y=164,z=267)
    solid=s3d.join(solid,*arms.children,*back.children)
    return s3d.group('chair_body',solid)


def arm_blocks(w=832,d=833,h=113,slit=10,notch=30,slot_end=-205,angle=45.8):
    x0=-w/2
    x1=w/2
    y0=-d/2
    y1=d/2
    profile=s3d.poly([(x0,y0),(x1-notch,y0),(x1-notch,slot_end),(x1,slot_end),(x1,y1),(slit/2,y1),(slit/2,slot_end),(-slit/2,slot_end),(-slit/2,y1),(x0,y1)])
    solid=s3d.extrude('seat_surround',profile,h=h)
    s3d.material(solid,'pine',color='#ad9574')
    return s3d.group('arm_blocks',s3d.at(solid,rz=angle))


def stepped_back(w=680,d=620,h=115,step_w=260,step_d=115,shift=-29,angle=45.8):
    profile=s3d.poly([(-w/2+shift,-d/2+step_d+shift),(-w/2+step_w+shift,-d/2+step_d+shift),(-w/2+step_w+shift,-d/2+shift),(w/2+shift,-d/2+shift),(w/2+shift,d/2+shift),(-w/2+shift,d/2+shift)])
    solid=s3d.extrude('back_step',profile,h=h)
    s3d.material(solid,'pine',color='#ad9574')
    solid=s3d.at(solid,rz=angle)
    crown=s3d.at(back_crown(),x=-38,y=1,z=h-1)
    solid=s3d.join(solid,*crown.children)
    return s3d.group('stepped_back',solid)


def back_crown(w=520,d=503,h=111.2,recess=165,rear=90,sx=-34,sy=-45,angle=45.8):
    profile=s3d.poly([(-w/2+sx,-d/2+recess+sy),(sx,-d/2+recess+sy),(sx,-d/2+sy),(w/2+sx,-d/2+sy),(w/2+sx,d/2+sy),(sx,d/2+sy),(sx,d/2-rear+sy),(-w/2+sx,d/2-rear+sy)])
    solid=s3d.extrude('raised_crown',profile,h=h)
    s3d.material(solid,'pine',color='#ad9574')
    return s3d.group('back_crown',s3d.at(solid,rz=angle))
