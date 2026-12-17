# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_brown_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_brown_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_brown_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    base = s3d.at(lower_section(), z=0)
    middle = s3d.at(middle_section(), z=58)
    return s3d.assembly("enclosure", s3d.join(base.children[0], *middle.children))


def lower_section(w=202, d=356, h=58, seam=1):
    solid = s3d.box("lower", w=w, d=d, h=h)
    s3d.chamfer(solid, d=seam, edges="top")
    s3d.chamfer(solid, d=seam, edges="bottom")
    s3d.material(solid, kind="plastic", color="#777777")
    return s3d.group("lower_section", solid)


def middle_section(w=202, d=356, h=38, seam=1, overlap=0.2):
    solid = s3d.at(s3d.box("middle", w=w, d=d, h=h+overlap*2), z=-overlap)
    s3d.chamfer(solid, d=seam, edges="top")
    s3d.chamfer(solid, d=seam, edges="bottom")
    s3d.material(solid, kind="plastic", color="#777777")
    upper = s3d.at(upper_section(), z=h)
    return s3d.group("middle_section", s3d.join(solid, *upper.children))


def upper_section(w=202, d=356, h=57, seam=1, overlap=0.2):
    solid = s3d.at(s3d.box("upper", w=w, d=d, h=h+overlap), z=-overlap)
    s3d.chamfer(solid, d=seam, edges="top")
    s3d.chamfer(solid, d=seam, edges="bottom")
    s3d.material(solid, kind="plastic", color="#777777")
    return s3d.group("upper_section", solid)
