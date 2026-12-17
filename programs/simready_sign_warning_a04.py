# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_warning_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_warning_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_warning_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def folding_sign():
    face = s3d.at(sign_face(), y=-196)
    back = s3d.at(opposing_face(), y=196)
    return s3d.assembly('folding_sign', face, back)


def sign_face(w=280, h=803, t=5, top_w=246, notch_w=144, notch_h=74, angle=79.4, side_x=95, side_d=180, side_h=700, side_z=90):
    skin = face_skin(w=w, h=h, t=t, top_w=top_w, notch_w=notch_w, notch_h=notch_h, angle=angle)
    web = side_web(t=t, d=side_d, h=side_h)
    web = s3d.at(web, x=side_x, y=196, z=side_z)
    twin = s3d.transform(s3d.copy(web), mirror='x')
    handle = s3d.at(handle_frame(), y=149, z=789)
    return s3d.group('sign_face', skin, web, twin, handle)


def face_skin(w, h, t, top_w, notch_w, notch_h, angle, inset=26, rise=8):
    outline = s3d.poly([(-w/2,0),(-w/2+(w-top_w)/2,h),(top_w/2,h),(w/2,0),(notch_w/2,0),(notch_w/2,notch_h),(-notch_w/2,notch_h),(-notch_w/2,0)], fillet=t)
    sheet = s3d.extrude('face_sheet', outline, h=t)
    panel = s3d.extrude('raised_face', s3d.poly([(-w/2+inset,notch_h+inset),(-top_w/2+inset,h-inset),(top_w/2-inset,h-inset),(w/2-inset,notch_h+inset),(0,notch_h+inset+rise)], fillet=rise), h=rise+t)
    sheet = s3d.join(sheet, panel)
    sheet = s3d.at(sheet, rx=angle)
    return s3d.material(sheet, 'plastic', color='#efc91d')


def side_web(t, d, h, top_d=50, tilt=8):
    web = s3d.loft('folding_web', s3d.station(z=0,w=t,d=d,y=-d/2,n=20), s3d.station(z=h,w=t,d=top_d,y=-top_d/2,n=20))
    web = s3d.at(web, rz=tilt)
    return s3d.material(web, 'plastic', color='#efc91d')


def handle_frame(w=224, h=170, t=5, top_w=188, opening_w=140, bar=22, angle=73):
    handle = handle_skin(w=w,h=h,t=t,top_w=top_w,opening_w=opening_w,bar=bar,angle=angle)
    return s3d.group('handle_frame', handle)


def handle_skin(w,h,t,top_w,opening_w,bar,angle):
    outline = s3d.poly([(-w/2,0),(-top_w/2,h),(top_w/2,h),(w/2,0)],fillet=t)
    solid = s3d.extrude('handle',outline,h=t)
    opening = s3d.extrude('handle_opening',s3d.rect(w=opening_w,d=h-bar,r=t),h=t*3)
    opening = s3d.at(opening,y=(h-bar)/2,z=-t)
    solid = s3d.cut(solid,opening)
    solid = s3d.at(solid,rx=angle)
    return s3d.material(solid,'plastic',color='#efc91d')


def opposing_face(w=280, h=803, t=5, top_w=246, notch_w=144, notch_h=74, angle=79.4, side_x=95, side_d=180, side_h=700, side_z=90):
    skin = face_skin(w=w,h=h,t=t,top_w=top_w,notch_w=notch_w,notch_h=notch_h,angle=angle)
    skin = s3d.transform(skin,mirror='y')
    web = side_web(t=t,d=side_d,h=side_h)
    web = s3d.at(web,x=side_x,y=196,z=side_z)
    web = s3d.transform(web,mirror='y')
    twin = s3d.transform(s3d.copy(web),mirror='x')
    handle = s3d.at(opposing_handle(),y=-149,z=789)
    return s3d.group('opposing_face',skin,web,twin,handle)


def opposing_handle(w=224,h=170,t=5,top_w=188,opening_w=140,bar=22,angle=73):
    handle = handle_skin(w=w,h=h,t=t,top_w=top_w,opening_w=opening_w,bar=bar,angle=angle)
    handle = s3d.transform(handle,mirror='y')
    return s3d.group('opposing_handle',handle)
