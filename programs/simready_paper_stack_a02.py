# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paper_stack_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paper_stack_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paper_stack_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheets():
    base = s3d.at(bottom_sheet(), z=0.58)
    return s3d.assembly("sheets", base)


def bottom_sheet(w=210, d=297, h=3.9, turn=-4.5):
    base = s3d.at(s3d.box("bottom", w=w, d=d, h=h), rz=turn)
    s3d.material(base, "plastic", color="#b6b6b2")
    lower = s3d.at(lower_sheet(), x=-2, z=3.6)
    middle = s3d.at(middle_sheet(), x=-2, z=7.3)
    upper = s3d.at(upper_sheet(), x=-2, z=11.2)
    top = s3d.at(top_sheet(), x=-1.8, z=16.6)
    base = s3d.join(base, *lower.children, *middle.children, *upper.children, *top.children)
    return s3d.group("bottom_sheet", base)


def lower_sheet(w=210, d=297, h=4.1, turn=-6):
    ob = s3d.at(s3d.box("lower", w=w, d=d, h=h), rz=turn)
    s3d.material(ob, "plastic", color="#b6b6b2")
    return s3d.group("lower_sheet", ob)


def middle_sheet(w=210, d=297, h=4.3, turn=8):
    ob = s3d.at(s3d.box("middle", w=w, d=d, h=h), rz=turn)
    s3d.material(ob, "plastic", color="#b6b6b2")
    return s3d.group("middle_sheet", ob)


def upper_sheet(w=210, d=297, h=5.7, turn=8.7):
    ob = s3d.at(s3d.box("upper", w=w, d=d, h=h), rz=turn)
    s3d.material(ob, "plastic", color="#b6b6b2")
    return s3d.group("upper_sheet", ob)


def top_sheet(w=210, d=297, h=5.5, turn=9.5):
    ob = s3d.at(s3d.box("top", w=w, d=d, h=h), rz=turn)
    s3d.material(ob, "plastic", color="#b6b6b2")
    return s3d.group("top_sheet", ob)
