# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-serviceTool_fluid_pump_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "serviceTool_fluid_pump_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/serviceTool_fluid_pump_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sprayer():
    tank_placed = s3d.at(tank(), x=38, y=-37)
    shoulder_handle_placed = s3d.at(shoulder_handle(), x=38, y=-103, z=532)
    pump_head_placed = s3d.at(pump_head(), x=40, y=105, z=663)
    return s3d.assembly("sprayer", tank_placed, shoulder_handle_placed, pump_head_placed)


def tank(w=430,d=430,h=686,shoulder=520,crown=184,back=130,groove=126,radius=120):
    solid=s3d.at(s3d.extrude("reservoir",s3d.rect(w=w,d=d,r=radius),h=shoulder),z=5)
    rib=s3d.extrude("front_rib",s3d.rect(w=w,d=180,r=35),h=310)
    s3d.chamfer(rib,d=30,edges="top")
    rib=s3d.at(rib,y=-125,z=5)
    top=s3d.loft("shoulders",s3d.station(z=shoulder,w=w,d=d,n=4),s3d.station(z=shoulder+30,w=w-30,d=350,y=groove/3,n=6),s3d.station(z=650,w=crown,d=168,y=back,n=8),s3d.station(z=h,w=80,d=80,y=back+5,n=2))
    s3d.join(solid,top,rib)
    tool=s3d.at(s3d.cylinder("channel",d=groove,h=w+40),x=-w/2-20,y=-d/2-26,z=125,ry=90)
    s3d.cut(solid,tool)
    rear=s3d.at(s3d.cylinder("rear_channel",d=groove,h=w+40),x=-w/2-20,y=d/2+35,z=140,ry=90)
    upper=s3d.at(s3d.copy(rear),z=395)
    s3d.cut(solid,rear,upper)
    notch=s3d.at(s3d.cylinder("bottom_notch",d=60,h=w+40),x=-w/2-20,z=-10,ry=90)
    notches=s3d.at(notch,on=s3d.grid(nx=True,ny=3,py=138))
    s3d.cut(solid,notches)
    s3d.material(solid,"plastic",color="#b8c39b")
    return s3d.group("tank_group",solid)


def shoulder_handle(w=44,d=245,h=122,grip=26):
    outline=s3d.poly([(-d/2,0),(-d/2,36),(-d/2+15,59),(-6,h-4),(16,h),(d/2,h),(d/2,h-grip),(31,h-grip),(4,97),(-74,52),(-85,16),(-d/2+grip,16),(-d/2+grip,0)])
    solid=s3d.extrude("grip",outline,h=w,both=True)
    s3d.fillet(solid,r=3)
    solid=s3d.at(solid,rx=90,rz=90)
    s3d.material(solid,"plastic",color="#b8c39b")
    return s3d.group("shoulder_handle_group",solid)


def pump_head(w=112,d=174,h=164,neck=93,collar_h=55,head_h=50,head_y=28):
    neck_solid=s3d.at(s3d.cylinder("neck",d=neck,h=collar_h),z=22,y=-6)
    step=s3d.at(s3d.cylinder("step",d=neck-23,h=40),z=75,y=-6)
    top=s3d.extrude("head",s3d.rect(w=w,d=d,r=12),h=head_h)
    s3d.fillet(top,r=5)
    top=s3d.at(top,z=h-head_h,y=head_y)
    outlet=s3d.at(s3d.cylinder("outlet",d=30,h=225),ry=90,x=-75,y=75,z=110)
    s3d.material(neck_solid,"plastic",color="#333b31")
    s3d.material(step,"plastic",color="#333b31")
    s3d.material(top,"plastic",color="#333b31")
    s3d.material(outlet,"plastic",color="#333b31")
    hose_placed = s3d.at(hose(), x=-30, y=47, z=-661)
    return s3d.group("pump_head_group",neck_solid,step,top,outlet,hose_placed)


def hose(w=505.2,d=166,h=818,t=27):
    path=s3d.spline([(-35,25,h-45),(-145,27,h-90),(-184,18,640),(-210,-10,476),(-235,-66,256),(-213,-54,129),(-177,-21,83),(30,77,14),(186,27,92),(237,-2,256),(224,24,476),(230,29,700),(210,30,760),(125,30,h-45)])
    solid=s3d.wire("hose",path=path,d=t)
    s3d.material(solid,"rubber",color="#292b28")
    return s3d.group("hose_group",solid)
