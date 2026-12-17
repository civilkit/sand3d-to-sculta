# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_center_b03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_center_b03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_center_b03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def frame():
    base = s3d.at(bottom_rail(), x=0, y=0, z=0)
    end = s3d.at(end_upright(), x=1931.5, z=62)
    twin = s3d.transform(s3d.copy(end), mirror="x")
    center = s3d.at(center_upright(), z=62)
    return s3d.assembly("frame", base, end, twin, center)


def bottom_rail(w=4001, d=177.4, h=105, flange_h=64, rib_d=84, radius=4):
    solid = s3d.box("bottom_flange", w=w, d=d, h=flange_h)
    rib = s3d.at(s3d.box("ledge", w=w, d=rib_d, h=h-flange_h+radius), z=flange_h-radius)
    solid = s3d.join(solid, rib)
    solid = s3d.fillet(solid, r=radius)
    s3d.material(solid, "painted_metal", color="#858784")
    return s3d.group("bottom_rail", solid)


def end_upright(w=138, d=123, h=447.3, web_d=84, spine_w=20, radius=2):
    solid = s3d.box("end_web", w=w, d=web_d, h=h)
    spine = s3d.at(s3d.box("end_spine", w=spine_w, d=d, h=h), x=(w-spine_w)/2)
    solid = s3d.join(solid, spine)
    solid = s3d.fillet(solid, r=radius)
    s3d.material(solid, "painted_metal", color="#858784")
    return s3d.group("end_upright", solid)


def center_upright(w=277, d=123, h=447.3, web_d=84, spine_w=42, radius=2):
    solid = s3d.box("center_web", w=w, d=web_d, h=h)
    spine = s3d.box("center_spine", w=spine_w, d=d, h=h)
    solid = s3d.join(solid, spine)
    solid = s3d.fillet(solid, r=radius)
    s3d.material(solid, "painted_metal", color="#858784")
    top = s3d.at(top_rail(), z=403.3)
    return s3d.group("center_upright", solid, top)


def top_rail(w=4001, d=177.4, h=106, flange_h=64, rib_d=84, radius=4):
    solid = s3d.at(s3d.box("top_cap", w=w, d=d, h=flange_h), z=h-flange_h)
    rib = s3d.box("top_rib", w=w, d=rib_d, h=h-flange_h+radius)
    solid = s3d.join(solid, rib)
    solid = s3d.fillet(solid, r=radius)
    s3d.material(solid, "painted_metal", color="#858784")
    return s3d.group("top_rail", solid)
