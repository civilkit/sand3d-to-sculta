# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(box_body(), z=0)
    return s3d.assembly("carton", body)


def box_body(w=150.5, d=211.8, h=79.5, t=2, r=1):
    body = s3d.box("carton_shell", w=w, d=d, h=h)
    s3d.fillet(body, r=r)
    cavity = s3d.box("interior", w=w-2*t, d=d-2*t, h=h-2*t)
    s3d.fillet(cavity, r=r)
    cavity = s3d.at(cavity, z=t)
    s3d.cut(body, cavity)
    s3d.material(body, kind="plastic", color="#a48760", roughness=0.85)
    band = s3d.at(top_band(), z=h-r)
    return s3d.group("box_body", body, band)


def top_band(w=34, d=207, h=4, t=1.2):
    profile = s3d.poly([(-w/2, 0), (-w/2, t), (-w/4, h*0.7), (-w/12, h), (w/12, h*0.8), (w/4, h*0.65), (w/2, t), (w/2, 0)])
    strip = s3d.extrude("sealing_band", profile, h=d, both=True)
    strip = s3d.at(strip, rx=90)
    s3d.material(strip, kind="plastic", color="#b59a71", roughness=0.6)
    return s3d.group("top_band", strip)
