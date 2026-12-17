# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_marker_alcohol_yellowGreen_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_marker_alcohol_yellowGreen_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_marker_alcohol_yellowGreen_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    main = s3d.at(main_bar(), x=-0.7382, z=0.026)
    cap = s3d.at(end_cap(), x=56.1118, z=0.356)
    image = s3d.transform(s3d.copy(cap), mirror="x", x=-1.4764)
    return s3d.assembly("bar", main, cap, image)


def main_bar(w=111.7, d=13.12, h=12.76, n=3.2):
    solid = s3d.extrude("bar_body", s3d.superellipse(w=h, d=d, n=n), h=w)
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, kind="aluminium", color="#888888", roughness=0.45)
    return s3d.group("main_bar", solid)


def end_cap(w=6, d=12.4, h=12.1, tip_d=10.8, tip_h=10.6, shoulder=2.2, bevel=0.3):
    solid = s3d.loft("cap", s3d.station(z=0, w=h, d=d, n=3.2), s3d.station(z=shoulder/2, w=h, d=d, n=3.2), s3d.station(z=shoulder, w=tip_h, d=tip_d, n=3.6), s3d.station(z=w-bevel, w=tip_h, d=tip_d, n=3.6), s3d.station(z=w, w=tip_h-bevel, d=tip_d-bevel, n=3.6))
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, kind="aluminium", color="#888888", roughness=0.45)
    return s3d.group("end_cap", solid)
