# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_socket_9_16in_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_socket_9_16in_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_socket_9_16in_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def socket():
    body = s3d.at(socket_body(), x=0, y=0, z=0)
    return s3d.assembly("socket", body)


def socket_body(d=19.08, h=27.58, neck_d=16.0, shoulder_z=14.1, neck_z=16.1, band_z=3.2, band_h=2.0, groove_d=17.9, drive_w=10.0, bore_d=14.6, bore_z=14.2, corner=0.7):
    profile = [(0,0), (d/2,0), (d/2,band_z), (groove_d/2,band_z+corner/2), (groove_d/2,band_z+band_h-corner/2), (d/2,band_z+band_h), (d/2,shoulder_z), (neck_d/2,neck_z), (neck_d/2,h), (0,h)]
    body = s3d.revolve("socket_shell", profile)
    drive = s3d.at(s3d.extrude("square_drive", s3d.rect(drive_w, drive_w, r=corner), h=bore_z+corner), rz=48)
    upper = s3d.at(s3d.extrude("hex_recess", s3d.polygon(n=6, d=bore_d), h=h-bore_z+corner), z=bore_z, rz=90)
    s3d.fillet(upper, r=corner, edges="side")
    body = s3d.cut(body, drive, upper)
    s3d.material(body, "chrome", color="#929497", roughness=0.28)
    return s3d.group("socket_body", body)
