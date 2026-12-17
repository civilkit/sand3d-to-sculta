# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-serviceTool_waste_oil_tank_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "serviceTool_waste_oil_tank_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/serviceTool_waste_oil_tank_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def storage_tank():
    body = s3d.at(tank_body(), y=-25)
    lid = s3d.at(ribbed_lid(), z=766)
    return s3d.assembly('storage_tank', body, lid)


def tank_body(w=1199, d=1999, h=778, lower_w=1172, bottom_d=1718, knee_d=1838, shoulder_d=1906, knee_z=205, shoulder_z=420, straight_z=628, r=35, channel_d=43, channel_w=232, channel_h=650, pitch=442, channel_y=257, tab_w=180, tab_d=112, tab_h=205, seam_z=762, seam_h=5, seam_depth=4):
    solid = s3d.loft('body', s3d.at(s3d.rect(lower_w, bottom_d, r=r), z=0), s3d.at(s3d.rect(lower_w, knee_d, r=r), z=knee_z), s3d.at(s3d.rect(lower_w, shoulder_d, r=r), z=shoulder_z), s3d.at(s3d.rect(w, d, r=r), z=straight_z), s3d.at(s3d.rect(w, d, r=r), z=h))
    tool = s3d.box('channel', channel_d*2, channel_w, channel_h)
    tools = s3d.at(tool, on=s3d.grid(1, 3, py=pitch), x=w/2, y=channel_y)
    reflected = [s3d.transform(s3d.copy(t), mirror='x') for t in tools]
    solid = s3d.cut(solid, tools, reflected)
    tabs = s3d.at(s3d.box('bottom_tab', tab_w, tab_d, tab_h), on=s3d.grid(1,2,py=bottom_d))
    solid = s3d.join(solid, tabs)
    outer = s3d.box('seam', w+seam_depth, d+seam_depth, seam_h)
    inner = s3d.extrude('seam_inside', s3d.rect(w-2*seam_depth, d-2*seam_depth, r=r), h=seam_h*3)
    inner = s3d.at(inner, z=-seam_h)
    groove = s3d.at(s3d.cut(outer, inner), z=seam_z)
    solid = s3d.cut(solid, groove)
    s3d.material(solid, 'plastic', color='#41484b', roughness=0.8)
    return s3d.group('tank_body', solid)


def ribbed_lid(w=1200, d=1999, h=374, edge_h=150, inner_h=266, inner_w=246, mid_w=630, mid_h=235, rib_h=57, rib_d=210, pitch=442, spine_d=1334, spine_y=357, end_y=-25, corner_r=35, recess_w=205, recess_d=230, recess_y=-749, recess_h=35):
    profile = s3d.poly([(-w/2,0),(w/2,0),(w/2,edge_h),(mid_w/2,mid_h),(inner_w/2,inner_h),(-inner_w/2,inner_h),(-mid_w/2,mid_h),(-w/2,edge_h)])
    roof = s3d.at(s3d.extrude('roof', profile, h=d), y=d/2+end_y, rx=90)
    ribs = s3d.at(s3d.extrude('ribs', profile, h=rib_d), on=s3d.grid(1,3,py=pitch), y=12+pitch+rib_d/2, z=rib_h, rx=90)
    end = s3d.at(s3d.extrude('end_roof', profile, h=699), y=-326, z=rib_h, rx=90)
    roof = s3d.join(roof, ribs, end)
    trim = s3d.at(s3d.extrude('outline', s3d.rect(w,d,r=corner_r), h=h), y=end_y)
    roof = s3d.intersect(roof, trim)
    spine = s3d.at(s3d.box('spine', inner_w, spine_d, h-inner_h+2), y=spine_y, z=inner_h-2)
    roof = s3d.join(roof, spine)
    notch = s3d.at(s3d.box('corner_recess', recess_w, recess_d, h), x=(w-recess_w)/2, y=recess_y, z=edge_h+rib_h-recess_h)
    twin = s3d.transform(s3d.copy(notch), mirror='x')
    roof = s3d.cut(roof, notch, twin)
    s3d.material(roof, 'plastic', color='#41484b', roughness=0.8)
    cap = s3d.at(round_cap(), y=-781, z=274)
    return s3d.group('ribbed_lid', roof, cap)


def round_cap(d=455, h=80, rim=12):
    cap = s3d.cylinder('cap', d=d, h=h-rim)
    rim_solid = s3d.at(s3d.tube('rim', d=d, d_in=d-2*rim, h=rim*2), z=h-rim*2)
    cap = s3d.join(cap, rim_solid)
    s3d.material(cap, 'plastic', color='#41484b', roughness=0.8)
    return s3d.group('round_cap', cap)
