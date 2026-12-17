# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_white_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_white_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_white_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    base = s3d.at(lower_section(), z=0)
    band = s3d.at(middle_band(), z=58)
    body = s3d.join(*base.children, *band.children)
    return s3d.assembly("enclosure", body)


def lower_section(w=202, d=356, h=58, seam=1, inset=1):
    solid = s3d.box("lower_section", w=w, d=d, h=h-seam)
    s3d.chamfer(solid, d=0.7)
    neck = s3d.at(s3d.box("lower_seam", w=w-inset*2, d=d-inset*2, h=seam*2), z=h-seam*2)
    solid = s3d.join(solid, neck)
    s3d.material(solid, kind="plastic", color="#a5a5a2")
    return s3d.group("lower_section", solid)


def middle_band(w=202, d=356, h=38, seam=1, inset=1):
    solid = s3d.box("middle_band", w=w, d=d, h=h-seam)
    s3d.chamfer(solid, d=0.7)
    neck = s3d.at(s3d.box("upper_seam", w=w-inset*2, d=d-inset*2, h=seam*2), z=h-seam*2)
    solid = s3d.join(solid, neck)
    upper = s3d.at(upper_section(), z=h)
    solid = s3d.join(solid, *upper.children)
    s3d.material(solid, kind="plastic", color="#a5a5a2")
    return s3d.group("middle_band", solid)


def upper_section(w=202, d=356, h=58):
    solid = s3d.box("upper_section", w=w, d=d, h=h)
    s3d.chamfer(solid, d=0.7)
    s3d.material(solid, kind="plastic", color="#a5a5a2")
    return s3d.group("upper_section", solid)
