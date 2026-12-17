# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sign():
    placed = s3d.at(plate(), x=5.127, y=1.624, z=0.05)
    return s3d.assembly("sign", placed)


def plate(t=10.25, w=179.7, h=259.9, corner=14, bevel=1.5):
    solid = s3d.extrude("plate", s3d.rect(w=w, d=h, r=corner), h=t)
    solid = s3d.fillet(solid, r=bevel, edges="top bottom")
    solid = s3d.at(solid, rx=90, rz=90, x=-t/2, z=h/2)
    s3d.material(solid, "painted_metal", color="#e6e6e6", roughness=0.5)
    return s3d.group("plate", solid)
