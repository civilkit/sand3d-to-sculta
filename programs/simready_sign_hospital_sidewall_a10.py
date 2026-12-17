# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def plaque():
    bar = s3d.at(edge_bar(), x=6.06, y=27.3, z=18.6)
    return s3d.assembly("plaque", bar)


def edge_bar(w=24.5, d=54, h=260.2, panel_y=155.6):
    bar = s3d.box("edge_bar", w=w, d=d, h=h)
    s3d.material(bar, "aluminium", color="#87898a", roughness=0.55)
    panel = s3d.at(sign_panel(), x=0, y=panel_y, z=0)
    return s3d.group("edge_bar", bar, panel)


def sign_panel(w=11, d=263.2, h=260.2, r=15):
    panel = s3d.extrude("panel", s3d.rect(w=d, d=h, r=r), h=w)
    panel = s3d.at(panel, x=-w/2, z=h/2, rx=90, rz=90)
    s3d.material(panel, "aluminium", color="#87898a", roughness=0.55)
    return s3d.group("sign_panel", panel)
