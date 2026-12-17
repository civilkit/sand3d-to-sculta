# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_brown_b09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_brown_b09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_brown_b09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(box_body(), y=0.3)
    panel = s3d.at(lid_panel(), x=85, y=0.3, z=156)
    image = s3d.transform(s3d.copy(panel), mirror="x")
    strip = s3d.at(closure_strip(), y=0.3, z=148.5)
    return s3d.assembly("carton", body, panel, image, strip)


def box_body(w=314.8, d=318.2, h=159, t=3, band_h=20, inset=0.7):
    base = s3d.box("bottom_band", w=w-inset*2, d=d-inset*2, h=band_h)
    upper = s3d.at(s3d.box("upper_walls", w=w, d=d, h=h-band_h+t), z=band_h-t)
    wall = s3d.join(base, upper)
    cavity = s3d.at(s3d.box("interior", w=w-2*t, d=d-2*t, h=h), z=t)
    wall = s3d.cut(wall, cavity)
    s3d.material(wall, kind="plastic", color="#99958c")
    return s3d.group("box_body", wall)


def lid_panel(w=144.8, d=316, h=4):
    panel = s3d.box("lid", w=w, d=d, h=h)
    s3d.material(panel, kind="plastic", color="#99958c")
    return s3d.group("lid_panel", panel)


def closure_strip(w=30, d=318.2, h=14, t=2):
    top = s3d.at(s3d.box("strip", w=w, d=d, h=t), z=h-t)
    tab = s3d.at(s3d.box("tab", w=w, d=t, h=h), y=-(d-t)/2)
    other = s3d.at(s3d.copy(tab), y=(d-t)/2)
    strip = s3d.join(top, tab, other)
    s3d.material(strip, kind="plastic", color="#99958c")
    return s3d.group("closure_strip", strip)
