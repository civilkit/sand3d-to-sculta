# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_marker_alcohol_chromeOrange_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_marker_alcohol_chromeOrange_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_marker_alcohol_chromeOrange_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def capped_bar():
    # Measured world placements: bar bottom and the two cap bottoms, in millimetres.
    main = s3d.at(body(), x=-2.31, y=-1.27, z=0.04)
    cap = s3d.at(end_cap(), x=-2.31, y=-58.87, z=0.77)
    terminal = s3d.at(terminal_cap(), x=-2.31, y=56.34, z=0.77)
    return s3d.assembly("capped_bar", main, cap, terminal)


def body(w=13.16, d=111.7, h=12.76, n=3.2):
    solid = s3d.extrude("bar", s3d.superellipse(w=w, d=h, n=n), h=d)
    solid = s3d.at(solid, rx=90, y=d/2, z=h/2)
    s3d.material(solid, kind="aluminium", color="#969896", roughness=0.45)
    return s3d.group("body", solid)


def end_cap(w=11.6, d=4.5, h=11.3, collar_w=12.6, collar_h=12.3, collar_d=1.1):
    cap = s3d.extrude("cap", s3d.superellipse(w=w, d=h, n=3.6), h=d)
    cap = s3d.at(cap, rx=90, y=d/2, z=h/2)
    collar = s3d.extrude("collar", s3d.superellipse(w=collar_w, d=collar_h, n=3.2), h=collar_d)
    collar = s3d.at(collar, rx=90, y=d/2, z=h/2)
    cap = s3d.join(cap, collar)
    s3d.material(cap, kind="plastic", color="#555957", roughness=0.5)
    return s3d.group("end_cap", cap)


def terminal_cap(w=11.6, d=4.5, h=11.3, collar_w=12.6, collar_h=12.3, collar_d=1.1):
    cap = s3d.extrude("cap", s3d.superellipse(w=w, d=h, n=3.6), h=d)
    cap = s3d.at(cap, rx=90, y=d/2, z=h/2)
    collar = s3d.extrude("collar", s3d.superellipse(w=collar_w, d=collar_h, n=3.2), h=collar_d)
    collar = s3d.at(collar, rx=90, y=-d/2+collar_d, z=h/2)
    cap = s3d.join(cap, collar)
    s3d.material(cap, kind="plastic", color="#555957", roughness=0.5)
    return s3d.group("terminal_cap", cap)
