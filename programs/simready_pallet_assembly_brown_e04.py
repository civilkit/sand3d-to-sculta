# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_brown_e04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_brown_e04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_brown_e04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_load():
    base = s3d.at(pallet(), y=4)
    load = s3d.at(stacked_load(), y=4, z=138)
    return s3d.assembly('pallet_load', base, load)


def pallet(w=1000, d=1200, h=140, board=100, t=20, block_d=80, pitch=449):
    runners = s3d.at(s3d.box('runner', w=board, d=d, h=t), on=s3d.grid(nx=3, px=pitch))
    blocks = s3d.at(s3d.box('block', w=board, d=block_d, h=h-3*t), on=s3d.grid(nx=3, ny=3, px=pitch, py=(d-block_d)/2), z=t)
    rails = s3d.at(s3d.box('cross_rail', w=w, d=block_d, h=t), on=s3d.grid(nx=1, ny=3, py=(d-block_d)/2), z=h-2*t)
    deck = s3d.at(s3d.box('deck_board', w=board, d=d, h=t), on=s3d.grid(nx=8, px=(w-board)/7), z=h-t)
    wood=s3d.join(runners[0],runners[1:],blocks,rails,deck)
    part = s3d.group('pallet',wood)
    s3d.material(part, 'pine', color='#9b805b')
    return part


def stacked_load(xs=(-498,-444,-29,235,270,295,495), ys=(-587,-290,-265,40,64,125,550,590), zs=(0,220,300,410,560,664,724), cube=402, gap=10, channel=4, band=140):
    a,b,c,e,f,g,j=xs
    p,q,r,t,u,v,y,k=ys
    floor,low,mid,shoulder,cap,step,top=zs
    half=cube/2
    third=cube/3
    solids=[]
    def block(name,x0,x1,y0,y1,z0,z1):
        return s3d.at(s3d.box(name,w=x1-x0,d=y1-y0,h=z1-z0),x=(x0+x1)/2,y=(y0+y1)/2,z=z0)
    for yy in (r-gap,v+gap+gap/2):
        solids.append(block('square_pack',b,b+cube,yy,yy+cube,floor,shoulder-gap/2))
    solids.append(block('end_pack',a,c,p,q,floor,shoulder))
    solids.append(block('long_pack',c,f,p+gap,t,floor,mid))
    solids.append(block('upper_pack',c,f,v,k,floor,mid))
    solids.append(block('corner_pack',f+gap,j,p+gap,r-gap,floor,mid))
    solids.append(block('corner_pack',f+gap,j,y-half+gap*2,k,floor,mid))
    solids.append(block('side_pack',f+gap,j-gap,r+gap,y-half+gap/2,floor,low))
    solids.append(block('side_course',f,j,r,y,floor+low,mid))
    solids.append(block('end_course',a,j,p,q,mid,shoulder))
    solids.append(block('end_infill',c,e,q,r,mid,shoulder))
    solids.append(block('side_course',e,j,q,k,mid,shoulder))
    solids.append(block('back_course',c,e,u,k,mid,shoulder))
    outer=block('upper_course',b,j,p,y,shoulder,cap)
    void=block('upper_recess',b+half,g,r,v+third-gap,shoulder-gap,cap+gap)
    central=block('central_extension',-band/2,band/2,q,r+gap,shoulder-gap,cap+gap)
    solids.append(s3d.cut(outer,void,central))
    solids.append(block('wide_end',a+gap,j-gap,p,q,shoulder,cap))
    solids.append(block('top',b+gap,g,p,y-gap,cap,top))
    solids.append(block('top_end',b+gap,j-gap,p,r+half-gap,cap,top))
    solids.append(block('top_step',g,j,r+half-gap,y,cap,step))
    body=s3d.join(solids[0],solids[1:])
    notch=block('edge_notch',a,b+third-gap,p-gap,p+half,cap+gap,top+gap)
    notch2=block('edge_notch',g,j+gap,y-gap*10,k+gap,cap+gap,top+gap)
    body=s3d.cut(body,notch,notch2)
    for xx in (b+third,c,e):
        tool=block('top_channel',xx-channel/2,xx+channel/2,p-gap,k+gap,top-channel,top+gap)
        body=s3d.cut(body,tool)
    for yy in (q,v+half):
        tool=block('cross_channel',a-gap,j+gap,yy-channel/2,yy+channel/2,top-channel,top+gap)
        body=s3d.cut(body,tool)
    for zz in (low,mid,shoulder,cap):
        outer=block('course_break',a-gap,j+gap,p-gap,k+gap,zz-channel/2,zz+channel/2)
        inner=block('break_core',a+channel,j-channel,p+channel,k-channel,zz-gap,zz+gap)
        body=s3d.cut(body,s3d.cut(outer,inner))
    part=s3d.group('stacked_load',body)
    s3d.material(part,'concrete',color='#a5a39c')
    return part
