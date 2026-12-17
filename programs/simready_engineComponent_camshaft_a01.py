# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-engineComponent_camshaft_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "engineComponent_camshaft_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/engineComponent_camshaft_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def camshaft():
    core = s3d.at(shaft(), x=-39.54, y=-14.57, z=21.31)
    cams = s3d.at(cam_lobes(), x=-39.54, y=-42, z=7.81)
    journals = s3d.at(bearing_journals(), x=-39.54, y=-39.5, z=7.31)
    end = s3d.at(plain_end(), x=-39.54, y=-286.62, z=7.31)
    flange = s3d.at(flange_end(), x=-39.54, y=235, z=0.31)
    return s3d.assembly('camshaft', core, cams, journals, end, flange)


def shaft(d=27, length=550):
    core = s3d.at(s3d.cylinder('core', d=d, h=length), y=length/2, z=d/2, rx=90)
    s3d.material(core, 'steel', color='#777a7c')
    return s3d.group('shaft', core)


def cam_lobes(r=18.5, tip=27, nose=12, width=13, bottom=27, origin=-42):
    solids=[]
    for y,a,b in [(-251,-160,20),(-195,-25,-160),(-129,65,-115),(-73,-160,65),(-8,-20,160),(49,110,20),(114,125,-70),(171,-155,-20)]:
        for shift,angle in [(-width/2,a),(width/2,b)]:
            cam=cam_shape(r=r,tip=tip,nose=nose,width=width)
            cam=s3d.at(cam, y=y-origin+shift+width/2, z=bottom, rx=90, ry=angle)
            s3d.material(cam,'steel',color='#777a7c')
            solids.append(cam)
    return s3d.group('cam_lobes',solids)

def cam_shape(r,tip,nose,width):
    zero=r-r
    profile=s3d.spline([(zero,-r),(r,zero),(nose,tip-nose),(zero,tip),(-nose,tip-nose),(-r,zero)],closed=True)
    return s3d.extrude('cam',profile,h=width)


def bearing_journals(d=55,width=23,pitch=122.5):
    solids=[]
    for y in [-pitch,0,pitch]:
        journal=s3d.at(s3d.cylinder('journal',d=d,h=width), y=y+width/2,z=d/2,rx=90)
        s3d.material(journal,'steel',color='#777a7c')
        solids.append(journal)
    return s3d.group('bearing_journals',solids)


def plain_end(d=55,length=35,neck=29,rim=3,band=49):
    main=s3d.at(s3d.cylinder('end_drum',d=d,h=length-rim*3),y=-length/2+length-rim*3,z=d/2,rx=90)
    ring=s3d.at(s3d.cylinder('end_rim',d=d,h=rim), y=length/2,z=d/2,rx=90)
    recess=s3d.at(s3d.cylinder('recess',d=band,h=rim*2+rim/10),y=length/2-rim,z=d/2,rx=90)
    s3d.join(main,ring,recess)
    s3d.material(main,'steel',color='#777a7c')
    return s3d.group('plain_end',main)


def flange_end(d=55,axis=34.5,start=-41,width=23,drum=59,drum_start=-6,drum_len=19,flange_y=22,plate=3,flange_d=57,tab_d=9,tab_radius=32.5,hub=27,hub_h=10,rim_h=1.5):
    journal=s3d.at(s3d.cylinder('end_journal',d=d,h=width),y=start+width,z=axis,rx=90)
    neck=s3d.at(s3d.cylinder('end_neck',d=40,h=45),y=flange_y,z=axis,rx=90)
    drum_ob=s3d.at(s3d.cylinder('drum',d=drum-rim_h,h=drum_len),y=drum_start+drum_len,z=axis,rx=90)
    rims=[]
    for y in [drum_start+rim_h,drum_start+drum_len]:
        rim=s3d.at(s3d.cylinder('drum_rim',d=drum,h=rim_h),y=y,z=axis,rx=90)
        rims.append(rim)
    flange=s3d.cylinder('flange',d=flange_d,h=plate)
    tabs=s3d.at(s3d.cylinder('tab',d=tab_d,h=plate),on=s3d.ring(n=6,r=tab_radius))
    s3d.join(flange,tabs)
    raised=s3d.at(s3d.cylinder('hub',d=hub,h=hub_h),z=plate-plate/10)
    s3d.join(flange,raised)
    flange=s3d.at(flange,y=flange_y,z=axis,rx=-90)
    s3d.join(journal,neck,drum_ob,rims,flange)
    s3d.material(journal,'steel',color='#777a7c')
    return s3d.group('flange_end',journal)
