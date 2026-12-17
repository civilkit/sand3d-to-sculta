# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-equipment_hoseReel_pressureWasher_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "equipment_hoseReel_pressureWasher_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/equipment_hoseReel_pressureWasher_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def hose_reel():
    base = s3d.at(foot(), x=15, y=20)
    reel = s3d.at(drum(), x=15, y=20, z=121.5)
    handle = s3d.at(handle_frame(), x=15, y=-68, z=187)
    line = s3d.at(hose(), x=0, y=0)
    return s3d.assembly('hose_reel', base, reel, handle, line)


def foot(w=183, d=156, h=191, t=3, span=168, support_d=98):
    base = s3d.box('base_plate', w=w, d=d, h=t)
    profile = s3d.poly([(-support_d/2,t),(support_d/2,t),(support_d/2,h-45),(support_d/3,h),(-support_d/3,h),(-support_d/2,h-45)])
    support = s3d.at(s3d.extrude('upright', profile, h=t), x=span/2, rx=90, rz=90)
    twin = s3d.transform(s3d.copy(support), mirror='x')
    s3d.material(base, 'painted_metal', color='#474c50')
    s3d.material(support, 'painted_metal', color='#474c50')
    s3d.material(twin, 'painted_metal', color='#474c50')
    return s3d.group('foot', base, support, twin)


def drum(w=158, d=139, web_d=210, web_t=6):
    solid = s3d.at(s3d.cylinder('barrel', d=d, h=w), x=-w/2, z=d/2, ry=90)
    web = s3d.at(s3d.tube('central_web', d=web_d, d_in=d-web_t, h=web_t), x=-web_t/2, z=d/2, ry=90)
    s3d.join(solid, web)
    s3d.material(solid, 'painted_metal', color='#51575b')
    flange_placed = s3d.at(flange(), x=62, z=-97.5)
    flange_image = s3d.transform(s3d.copy(flange_placed), mirror='x')
    return s3d.group('drum', solid, flange_placed, flange_image)


def flange(d=334, hub=100, t=2, dish=62, axis_h=167, rim_in=142, neck=105, return_end=-14, face=18):
    profile = s3d.poly([(neck,-dish),(neck,return_end),(neck+4,return_end+5),(neck+9,return_end+9),(rim_in,-t),(d/2,0),(d/2,t),(rim_in,0),(neck+7,return_end+11),(neck+2,return_end+7),(neck-t,return_end),(neck-t,-dish)])
    web = s3d.at(s3d.revolve('dish', profile), z=axis_h, ry=90)
    rim = s3d.at(s3d.tube('outer_rim', d=d, d_in=d-7, h=5), x=-2, z=axis_h, ry=90)
    hubcap = s3d.at(s3d.cylinder('hub', d=hub, h=5), x=face, z=axis_h, ry=90)
    axle = s3d.at(s3d.cylinder('axle', d=20, h=28), x=face, z=axis_h, ry=90)
    for obj in [web,rim,hubcap,axle]:
        s3d.material(obj, 'painted_metal', color='#68727a')
    return s3d.group('flange', web,rim,hubcap,axle)


def handle_frame(w=178, d=186, h=180, t=4, grip_h=86, grip_d=14, cheek_w=35):
    profile = s3d.poly([(d/2,0),(d/2,48),(-d/2,h),(-d/2,h-grip_h)])
    arm = s3d.at(s3d.extrude('sloping_arm', profile, h=t), x=w/2-t, rx=90, rz=90)
    twin = s3d.transform(s3d.copy(arm), mirror='x')
    rail = s3d.at(s3d.box('grip_top', w=w, d=grip_d, h=t), y=-d/2+grip_d/2, z=h-t)
    lower = s3d.at(s3d.box('grip_lower', w=w, d=grip_d, h=t), y=-d/2+grip_d/2, z=h-grip_h)
    cheek = s3d.at(s3d.box('grip_cheek', w=cheek_w, d=t, h=grip_h), x=(w-cheek_w)/2, y=-d/2+grip_d/2, z=h-grip_h)
    other = s3d.transform(s3d.copy(cheek), mirror='x')
    for obj in [arm,twin,rail,lower,cheek,other]:
        s3d.material(obj, 'painted_metal', color='#454c50')
    return s3d.group('handle_frame',arm,twin,rail,lower,cheek,other)


def hose(d=10, fitting_d=17, ground=7, hub_z=191, shoulder_z=165, drop_z=80, bend_z=28, end_z=10, end_x=125, end_y=-62, fitting_l=22, fitting_lean=65):
    path = s3d.spline([(113,10,hub_z),(102,-100,shoulder_z),(101,-112,drop_z),(109,-162,bend_z),(100,-203,end_z),(24,-215,ground),(-74,-183,ground),(-119,-70,ground),(-122,104,ground),(-71,196,ground),(39,213,ground),(153,168,ground),(204,78,ground),(178,-20,end_z),(end_x,end_y,end_z)])
    line = s3d.wire('hose', path=path, d=d)
    end = s3d.at(s3d.cylinder('coupling', d=fitting_d, h=fitting_l), x=end_x, y=end_y, z=end_z, ry=-fitting_lean)
    s3d.material(line,'rubber',color='#252b2c')
    s3d.material(end,'brass',color='#a48c56')
    return s3d.group('hose',line,end)
