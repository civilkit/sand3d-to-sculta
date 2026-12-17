# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_sponge_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_sponge_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_sponge_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    body_placed = s3d.at(body(), z=1.8)
    lid_placed = s3d.at(lid(), z=29.7)
    return s3d.assembly("box", body_placed, lid_placed)


def body(w=70, d=100, h=28.2, r=0.6, seam=0.4):
    base = s3d.extrude("body", s3d.rect(w=w, d=d, r=r), h=h-seam)
    s3d.chamfer(base, d=r/2, edges="bottom")
    rim = s3d.at(s3d.extrude("rim", s3d.rect(w=w-seam*2, d=d-seam*2, r=r), h=seam*2), z=h-seam*2)
    base = s3d.join(base, rim)
    s3d.material(base, kind="plastic", color="#e6e6e6")
    return s3d.group("body_group", base)


def lid(w=70.4, d=100.2, h=2.5, r=0.6):
    top = s3d.extrude("lid", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.chamfer(top, d=r/2, edges="top")
    s3d.material(top, kind="plastic", color="#e6e6e6")
    return s3d.group("lid_group", top)
