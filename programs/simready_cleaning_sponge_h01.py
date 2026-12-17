# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_sponge_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_sponge_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_sponge_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    base = s3d.at(body(), x=0, y=0, z=1.8)
    return s3d.assembly("box", base)


def body(w=78.5, d=148.5, h=41.8, r=1.2, cap_z=41.5):
    solid = s3d.box("body", w=w, d=d, h=h)
    solid = s3d.fillet(solid, r=r)
    s3d.material(solid, kind="plastic", color="#777777")
    cap = s3d.at(top_cap(), x=0, y=0, z=cap_z)
    return s3d.group("body_group", solid, cap)


def top_cap(w=78.5, d=148.5, h=3.8, r=0.8):
    solid = s3d.box("top_cap", w=w, d=d, h=h)
    solid = s3d.fillet(solid, r=r)
    s3d.material(solid, kind="plastic", color="#777777")
    return s3d.group("top_cap_group", solid)
