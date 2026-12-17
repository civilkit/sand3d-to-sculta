# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_center_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_center_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_center_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def frame():
    panel = s3d.at(middle_panel(), z=60)
    bottom = s3d.at(bottom_rail(), z=0)
    top = s3d.at(top_rail(), z=466.3)
    post = s3d.at(end_upright(), x=1931.5, z=60)
    twin = s3d.transform(s3d.copy(post), mirror="x")
    return s3d.assembly("frame", panel, bottom, top, post, twin)


def middle_panel(w=1135, d=84, h=451.3, strip_w=41, strip_d=123, strip_x=430):
    panel = s3d.box("panel", w=w, d=d, h=h)
    strip = s3d.at(s3d.box("upright_strip", w=strip_w, d=strip_d, h=h), x=strip_x)
    twin = s3d.transform(s3d.copy(strip), mirror="x")
    panel = s3d.join(panel, strip, twin)
    panel = s3d.fillet(panel, r=4)
    s3d.material(panel, "painted_metal", color="#777b7d")
    return s3d.group("middle_panel", panel)


def bottom_rail(w=4001, d=177.4, h=105, lip_h=64, web_d=84, radius=4):
    lip = s3d.box("bottom_lip", w=w, d=d, h=lip_h)
    web = s3d.box("bottom_ledge", w=w, d=web_d, h=h)
    rail = s3d.join(lip, web)
    rail = s3d.fillet(rail, r=radius)
    s3d.material(rail, "painted_metal", color="#777b7d")
    return s3d.group("bottom_rail", rail)


def top_rail(w=4001, d=177.4, h=105, lip_h=64, web_d=84, radius=4):
    lip = s3d.at(s3d.box("top_lip", w=w, d=d, h=lip_h), z=h-lip_h)
    web = s3d.box("top_ledge", w=w, d=web_d, h=h)
    rail = s3d.join(lip, web)
    rail = s3d.fillet(rail, r=radius)
    s3d.material(rail, "painted_metal", color="#777b7d")
    return s3d.group("top_rail", rail)


def end_upright(w=138, d=84, h=451.3, strip_w=20, strip_d=123, radius=2):
    post = s3d.box("post", w=w, d=d, h=h)
    strip = s3d.at(s3d.box("end_strip", w=strip_w, d=strip_d, h=h), x=(w-strip_w)/2)
    post = s3d.join(post, strip)
    post = s3d.fillet(post, r=radius)
    s3d.material(post, "painted_metal", color="#777b7d")
    return s3d.group("end_upright", post)
