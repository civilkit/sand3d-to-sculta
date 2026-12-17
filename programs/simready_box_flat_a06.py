# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(box_body(), x=-0.1071, y=3.09, z=0)
    return s3d.assembly("enclosure", body)


def box_body(w=279.1, d=295, h=85.44, base=2, top=82, t=1.5, band_w=32, band_x=4, groove=2):
    outer = s3d.at(s3d.box("case", w=w, d=d, h=top-base), z=base)
    inner = s3d.at(s3d.box("interior", w=w-2*t, d=d-2*t, h=top-base-2*t), z=base+t)
    case = s3d.cut(outer, inner)
    profile = s3d.poly([(-band_w/2, 0), (band_w/2, 0), (groove/2, h-top), (groove/2, h-top-t), (-groove/2, h-top-t), (-groove/2, h-top)])
    band = s3d.extrude("dividing_band", profile, h=d-t*2, both=True)
    band = s3d.at(band, x=band_x, y=0, z=top-t/2, rx=90)
    case = s3d.join(case, band)
    s3d.material(case, "plastic", color="#888888", roughness=0.65)
    return s3d.group("box_body", case)
