# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def toilet_sign():
    strip = s3d.at(edge_strip(), y=27)
    return s3d.assembly("toilet_sign", strip)


def edge_strip(w=24.47, d=54, h=260.2, r=1.5, panel_y=155.1):
    strip = s3d.extrude("mounting_strip", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.fillet(strip, r=r, edges="top")
    s3d.material(strip, "aluminium", color="#858585", roughness=0.55)
    panel = s3d.at(sign_panel(), y=panel_y)
    return s3d.group("edge_strip", strip, panel)


def sign_panel(w=10.5, d=264.2, h=260.2, r=15):
    panel = s3d.extrude("panel", s3d.rect(w=d, d=h, r=r), h=w)
    panel = s3d.at(panel, x=-w/2, z=h/2, rx=90, rz=90)
    s3d.material(panel, "aluminium", color="#858585", roughness=0.55)
    return s3d.group("sign_panel", panel)
