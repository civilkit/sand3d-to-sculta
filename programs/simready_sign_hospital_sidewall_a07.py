# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_a07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_a07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_a07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def plaque():
    bar = s3d.at(mounting_bar(), y=27)
    return s3d.assembly("plaque", bar)


def mounting_bar(w=24.47, d=54, h=260.2, panel_y=155.1):
    bar = s3d.box("mounting_bar", w=w, d=d, h=h)
    s3d.material(bar, "aluminium", color="#858585", roughness=0.45)
    blade = s3d.at(panel(), y=panel_y)
    return s3d.group("mounting_bar_group", bar, blade)


def panel(w=10.5, d=264.2, h=260.2, r=15):
    blade = s3d.extrude("panel", s3d.rect(w=h, d=d, r=r), h=w)
    blade = s3d.at(blade, x=-w / 2, z=h / 2, ry=90)
    s3d.material(blade, "aluminium", color="#999999", roughness=0.5)
    return s3d.group("panel_group", blade)
