# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_a13).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_a13" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_a13, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sign():
    panel_placed = s3d.at(panel(), x=13.65, y=183.3, z=14.4)
    return s3d.assembly("sign", panel_placed)


def panel(w=10.5, d=263.2, h=260.2, corner=14):
    plate = s3d.extrude("panel", s3d.rect(w=d, d=h, r=corner), h=w)
    plate = s3d.at(plate, x=-w/2, z=h/2, rx=90, rz=90)
    s3d.material(plate, "painted_metal", color="#858585", roughness=0.6)
    bar = s3d.at(edge_bar(), x=0, y=28-183.3, z=0)
    return s3d.group("panel", plate, bar)


def edge_bar(w=24.47, d=54.6, h=260.2, radius=1.2, seam=1.2):
    bar = s3d.extrude("edge_bar", s3d.rect(w=w, d=d, r=radius), h=h)
    groove = s3d.at(s3d.box("seam", w=w, d=seam, h=h+seam*2), y=d/2-seam, z=-seam)
    core = s3d.at(s3d.box("core", w=w/2, d=seam*3, h=h+seam*4), y=d/2-seam, z=-seam*2)
    groove = s3d.cut(groove, core)
    bar = s3d.cut(bar, groove)
    s3d.material(bar, "painted_metal", color="#797979", roughness=0.55)
    return s3d.group("edge_bar", bar)
