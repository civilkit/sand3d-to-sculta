# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_socket_11_32in_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_socket_11_32in_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_socket_11_32in_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def socket():
    body = s3d.at(socket_body(), x=0, y=0, z=0)
    return s3d.assembly("socket", body)

def socket_body(d=15.54, h=28.35, neck_d=10.12, shoulder_z=14.9, neck_z=16.95, groove_low=4.2, groove_high=6.5, groove_d=14.35, bevel=0.45, drive_depth=13.0, drive_d=14.6, corner_r=1.5, hex_d=9.65):
    r = d / 2
    nr = neck_d / 2
    gr = groove_d / 2
    profile = s3d.poly([(0,0),(r,0),(r,groove_low),(gr,groove_low+bevel),(gr,groove_high-bevel),(r,groove_high),(r,shoulder_z),(nr,neck_z),(nr,h),(0,h)])
    body = s3d.revolve("turned_body", profile)
    drive = s3d.extrude("square_drive", s3d.polygon(n=4, d=drive_d), h=drive_depth)
    s3d.fillet(drive, r=corner_r, edges="side")
    body = s3d.cut(body, drive)
    hex_tool = s3d.at(s3d.extrude("hex_bore", s3d.polygon(n=6, d=hex_d), h=h), z=drive_depth, rz=30)
    s3d.fillet(hex_tool, r=bevel, edges="side")
    body = s3d.cut(body, hex_tool)
    s3d.material(body, kind="chrome", color="#989a9c", roughness=0.28)
    return s3d.group("socket_body", body)