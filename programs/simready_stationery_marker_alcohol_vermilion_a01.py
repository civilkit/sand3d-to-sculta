# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_marker_alcohol_vermilion_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_marker_alcohol_vermilion_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_marker_alcohol_vermilion_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    # Measured world placements: shaft centre, cap centre, and twice the symmetry-plane coordinate.
    main = s3d.at(body(), x=-0.74, z=0.01)
    cap = s3d.at(end_projection(), x=-58.09, z=0.34)
    twin = s3d.transform(s3d.copy(cap), mirror="x", x=-1.48)
    return s3d.assembly("bar", main, cap, twin)


def body(w=111.7, d=13.12, h=12.76, n=3.2):
    solid = s3d.extrude("shaft", s3d.superellipse(w=h, d=d, n=n), h=w)
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, "aluminium", color="#b8b8b8", roughness=0.45)
    return s3d.group("body", solid)


def end_projection(w=5, d=12.4, h=12.1, cap_d=11.1, cap_h=10.9, rim_l=1.3):
    solid = s3d.loft("stepped_cap", s3d.station(z=0, w=cap_h, d=cap_d, n=3.6), s3d.station(z=w-rim_l, w=cap_h, d=cap_d, n=3.6), s3d.station(z=w-rim_l/2, w=h, d=d, n=3.2), s3d.station(z=w, w=h, d=d, n=3.2))
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, "aluminium", color="#b8b8b8", roughness=0.45)
    return s3d.group("end_projection", solid)
