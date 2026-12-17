# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-detector_smoke_fire_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "detector_smoke_fire_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/detector_smoke_fire_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    base = s3d.at(body(), z=0)
    band = s3d.at(recessed_band(), z=48)
    return s3d.assembly("enclosure", base, band)


def body(w=122.3, bottom=107, upper=117, h=48, shoulder=8, n_bottom=2.7, n_shoulder=2.5, n_top=2.1):
    lower = s3d.loft("base_transition", s3d.station(z=0, w=bottom, d=bottom, n=n_bottom), s3d.station(z=shoulder, w=w, d=w, n=n_shoulder))
    wall = s3d.loft("wall", s3d.station(z=shoulder-0.2, w=w, d=w, n=n_shoulder), s3d.station(z=h, w=upper, d=upper, n=n_top))
    solid = s3d.join(lower, wall)
    s3d.material(solid, "plastic", color="#e8e7e2")
    return s3d.group("body", solid)


def recessed_band(w=117, top=116, inner=92, h=6, t=1.2, support_d=58, support_inner=54, support_h=16):
    solid = s3d.loft("rim", s3d.station(z=0, w=w, d=w, n=2.1), s3d.station(z=h, w=top, d=top, n=2))
    hollow = s3d.cone("recess", d=inner, h=h+t, d2=top+t)
    solid = s3d.cut(solid, hollow)
    support = s3d.tube("lid_support", d=support_d, d_in=support_inner, h=support_h)
    s3d.material(solid, "plastic", color="#babbb8")
    s3d.material(support, "plastic", color="#babbb8")
    lid_placed = s3d.at(lid(), z=10)
    return s3d.group("recessed_band", solid, support, lid_placed)


def lid(w=100, h=9.85, edge_z=3, edge_top=5, mid=84, upper=52, tip=4, thickness=2.5, outline_n=3):
    solid = s3d.loft("lid", s3d.station(z=edge_z, w=w, d=w, n=outline_n), s3d.station(z=edge_top, w=w, d=w, n=outline_n), s3d.station(z=7, w=mid, d=mid, n=outline_n), s3d.station(z=9, w=upper, d=upper, n=2.4), s3d.station(z=h, w=tip, d=tip, n=2))
    void = s3d.loft("underside", s3d.station(z=0, w=w+thickness, d=w+thickness, n=outline_n), s3d.station(z=edge_z, w=w-thickness, d=w-thickness, n=outline_n), s3d.station(z=7-thickness, w=mid, d=mid, n=outline_n), s3d.station(z=h-thickness, w=tip, d=tip, n=2))
    solid = s3d.cut(solid, void)
    s3d.material(solid, "plastic", color="#eeede8")
    return s3d.group("lid", solid)
