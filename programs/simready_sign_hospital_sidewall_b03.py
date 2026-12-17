# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_b03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_b03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_b03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def plaque():
    panel = s3d.at(plaque_panel(), x=5.0, y=1.624, z=0.05)
    return s3d.assembly("plaque", panel)


def plaque_panel(w=10.0, d=179.7, h=259.9, corner_r=15.0, edge_r=1.0):
    panel = s3d.extrude("panel", s3d.rect(w=d, d=h, r=corner_r), h=w, both=True)
    panel = s3d.fillet(panel, r=edge_r, edges="top bottom")
    panel = s3d.at(panel, rx=90, rz=90, z=h / 2)
    s3d.material(panel, kind="painted_metal", color="#888888", roughness=0.5)
    return s3d.group("plaque_panel", panel)
