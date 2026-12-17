# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-brakeSystem_brake_pad_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "brakeSystem_brake_pad_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/brakeSystem_brake_pad_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cover():
    # Measured plate centre, underside half centre, and the three seating heights.
    centre_x, centre_y, body_x, body_y = -0.34, 1.72, 29.66, 1
    plate_z, panel_z = 11.6, 15.5
    plate = s3d.at(top_plate(), x=centre_x, y=centre_y, z=plate_z)
    body = s3d.at(inset_body(), x=body_x, y=body_y)
    twin = s3d.transform(s3d.copy(body), mirror="x", x=centre_x*2)
    panel = s3d.at(central_panel(), x=centre_x, y=centre_y, z=panel_z)
    return s3d.assembly("cover", plate, body, twin, panel)


def top_plate(w=145, d=53.65, h=4, waist=22, tab=5, tab_d=3, pitch=7):
    outline = s3d.poly([(-w/2,-d/2), (w/2,-d/2), (w/2,d/2), s3d.spline([(w/2,d/2),(w/2-8,d/2-1),(waist*2,d/2-6),(0,d/2)]), s3d.spline([(0,d/2),(-waist*2,d/2-6),(-w/2+8,d/2-1),(-w/2,d/2)] )])
    plate = s3d.extrude("plate", outline, h=h)
    tabs = s3d.at(s3d.extrude("tabs", s3d.rect(w=tab*2,d=tab_d,r=tab_d/3),h=h),on=s3d.grid(nx=2,ny=2,px=w,py=pitch),y=-4)
    s3d.join(plate,tabs)
    s3d.material(plate,kind="plastic",color="#292c30")
    return s3d.group("top_plate",plate)


def inset_body(w=59,d=44,h=11.8,foot=45, shoulder=43, tip_y=5, gap=1):
    p = s3d.poly([(-w/2+gap/2,-d/2),(shoulder-w/2,-d/2),s3d.spline([(shoulder-w/2,-d/2),(w/2-2,-5),(w/2,0),(w/2,tip_y)]),s3d.spline([(w/2,tip_y),(w/2-3,10),(0,d/2-3),(-w/2+gap/2,d/2)])])
    body = s3d.extrude("body",p,h=h)
    slope = s3d.loft("slope",s3d.station(z=0,w=foot*2,d=d*2,x=-w/2,n=100),s3d.station(z=h/2,w=w*2,d=d*2,x=-w/2,n=100),s3d.station(z=h,w=w*2,d=d*2,x=-w/2,n=100))
    s3d.intersect(body,slope)
    s3d.material(body,kind="plastic",color="#202327")
    return s3d.group("inset_body",body)


def central_panel(w=114,d=53,h=1.25, front=33, end_y=12, inner_y=-23, lug_w=5,lug_d=3,lug_pitch=61):
    p = s3d.poly([(-front,inner_y),(front,inner_y),s3d.spline([(front,inner_y),(front+8,inner_y+5),(w/2-7,0),(w/2,end_y-5)]),(w/2,end_y),s3d.spline([(w/2,end_y),(w/4,d/2-5),(0,d/2)]),s3d.spline([(0,d/2),(-w/4,d/2-5),(-w/2,end_y)]),(-w/2,end_y-5),s3d.spline([(-w/2,end_y-5),(-w/2+7,0),(-front-8,inner_y+5),(-front,inner_y)])])
    panel = s3d.extrude("panel",p,h=h)
    lug = s3d.box("edge_lug",w=lug_w,d=lug_d,h=h)
    lugs = s3d.at(lug,on=s3d.grid(nx=2,px=lug_pitch),y=inner_y)
    crown = s3d.at(s3d.box("crown_lug",w=lug_w,d=lug_d,h=h),y=d/2-lug_d/2)
    s3d.join(panel,lugs,crown)
    s3d.material(panel,kind="plastic",color="#292c30")
    return s3d.group("central_panel",panel)
