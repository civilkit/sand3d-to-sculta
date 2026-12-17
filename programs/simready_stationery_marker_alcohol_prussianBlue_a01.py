# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_marker_alcohol_prussianBlue_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_marker_alcohol_prussianBlue_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_marker_alcohol_prussianBlue_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar():
    # Measured axis centre and bottom heights, rounded to hundredths of a millimetre.
    axis_x = -0.74
    body_placed = s3d.at(body(), x=axis_x, z=0.03)
    end_cap_placed = s3d.at(end_cap(), x=-58.16, z=0.31)
    end_cap_image = s3d.transform(s3d.copy(end_cap_placed), mirror="x", x=2 * axis_x)
    return s3d.assembly("bar", body_placed, end_cap_placed, end_cap_image)


def body(w=111, d=13.12, h=12.76, n=3.2):
    solid = s3d.extrude("bar_body", s3d.superellipse(w=h, d=d, n=n), h=w, both=True)
    solid = s3d.at(solid, ry=90, z=h / 2)
    s3d.material(solid, kind="aluminium", color="#b8b8b8", roughness=0.45)
    return s3d.group("body_group", solid)


def end_cap(w=4.85, d=12.5, h=12.2, cap_d=10.9, cap_h=10.7, cap_l=3.3, rim=0.65):
    cap = s3d.loft("cap", s3d.station(z=0, w=cap_h, d=cap_d, n=3.6), s3d.station(z=cap_l-rim/2, w=cap_h, d=cap_d, n=3.6), s3d.station(z=w-rim*1.5, w=h, d=d, n=3.2), s3d.station(z=w, w=h, d=d, n=3.2))
    cap = s3d.at(cap, ry=90, x=-w/2, z=h/2)
    s3d.material(cap, kind="aluminium", color="#b8b8b8", roughness=0.45)
    return s3d.group("end_cap_group", cap)
