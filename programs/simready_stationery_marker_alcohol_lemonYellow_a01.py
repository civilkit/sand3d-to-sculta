# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_marker_alcohol_lemonYellow_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_marker_alcohol_lemonYellow_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_marker_alcohol_lemonYellow_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    body = s3d.at(main_bar(), x=-0.7382, z=0.017)
    cap = s3d.at(end_cap(), x=56.2118, z=0.297)
    twin = s3d.transform(s3d.copy(cap), mirror="x", x=-1.4764)
    return s3d.assembly("bar", body, cap, twin)


def main_bar(w=110, d=13.12, h=12.76, n=3.2):
    solid = s3d.extrude("body", s3d.superellipse(w=h, d=d, n=n), h=w)
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, "aluminium", color="#888888", roughness=0.45)
    return s3d.group("main_bar", solid)


def end_cap(w=5.8, d=12.5, h=12.2, cap_d=11, cap_h=10.9, collar=1.1, rim=0.35):
    root = s3d.loft("collar", s3d.station(z=0, w=h, d=d, n=3.2), s3d.station(z=rim, w=h, d=d, n=3.2), s3d.station(z=collar, w=cap_h, d=cap_d, n=3.6))
    tip = s3d.extrude("tip", s3d.superellipse(w=cap_h, d=cap_d, n=3.6), h=w-collar+rim)
    tip = s3d.at(tip, z=collar-rim)
    solid = s3d.join(root, tip)
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, "aluminium", color="#888888", roughness=0.45)
    return s3d.group("end_cap", solid)
