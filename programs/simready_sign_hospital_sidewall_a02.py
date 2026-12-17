# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def elevator_sign():
    plate = s3d.at(sign_plate(), y=178.1)
    return s3d.assembly("elevator_sign", plate)


def sign_plate(w=10.8, d=272.2, h=260.2, corner=15):
    plate = s3d.extrude("plate", s3d.rect(w=d, d=h, r=corner), h=w)
    plate = s3d.at(plate, rx=90, rz=90, x=-w / 2, z=h / 2)
    s3d.material(plate, kind="painted_metal", color="#858585", roughness=0.55)
    bar = s3d.at(edge_bar(), y=-151.1)
    return s3d.group("sign_plate", plate, bar)


def edge_bar(w=24.47, d=54, h=260.2, radius=1):
    bar = s3d.extrude("bar", s3d.rect(w=w, d=d, r=radius), h=h)
    s3d.fillet(bar, r=radius / 2, edges="top bottom")
    s3d.material(bar, kind="painted_metal", color="#858585", roughness=0.55)
    return s3d.group("edge_bar", bar)
