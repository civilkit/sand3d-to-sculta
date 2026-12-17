# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-bodyPart_side_skirt_right_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "bodyPart_side_skirt_right_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/bodyPart_side_skirt_right_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def formed_strip():
    channel = s3d.at(channel_span(), x=-38.4, y=79.25, z=4.5)
    extension = s3d.at(extension_span(), x=-48, y=597.25, z=0.5)
    return s3d.assembly('formed_strip', channel, extension)

def channel_span(w=160.8, d=625.5, h=74.8, t=3.5, floor=-42, edge=62, bend=24, lip=13):
    a=-w/2
    b=w/2
    profile=s3d.poly([(a,h), s3d.spline([(a+9,bend),(floor-18,5),(floor,0)]), (edge,0),(edge,t),(edge-2,t*2),(edge+3,lip-t),(b,lip-t),(b,lip),(edge+3,lip),(edge-11,t),(floor,t),s3d.spline([(floor-18,8),(a+12,bend),(a+t,h)])])
    sheet=s3d.at(s3d.extrude('bent_sheet',profile,h=d), y=d/2, rx=90)
    outline=s3d.poly([(a,-d/2),(b,-d/2),(b,d/2),(-45,d/2),s3d.spline([(-35,100),(-42,20),(-60,-80),(a,-160)])])
    trim=s3d.extrude('outline',outline,h=h+t)
    sheet=s3d.intersect(sheet,trim)
    s3d.material(sheet,'aluminium',color='#999b9c')
    return s3d.group('channel_span',sheet)

def extension_span(w=142,d=472.5,h=66,t=3.5, floor=-29, edge=70):
    a=-w/2
    profile=s3d.poly([(edge,0),(floor,0),s3d.spline([(floor-18,2),(floor-27,10),(a+8,28),(a,h)]),(a+t,h),s3d.spline([(a+12,28),(floor-24,13),(floor-16,6),(floor,t)]),(edge,t)])
    sheet=s3d.at(s3d.extrude('extension_sheet',profile,h=d),y=d/2,rx=90)
    outline=s3d.poly([(-35,-d/2),(edge,-d/2),(edge,d/2),(a,d/2),(a,174),s3d.spline([(-54,135),(-39,92),(-31,10),(-35,-d/2)])])
    trim=s3d.extrude('outline',outline,h=h+t)
    sheet=s3d.intersect(sheet,trim)
    s3d.material(sheet,'aluminium',color='#999b9c')
    return s3d.group('extension_span',sheet)
