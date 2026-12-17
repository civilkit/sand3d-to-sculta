# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    base = s3d.at(lower_body(), z=0)
    upper = s3d.at(band_stack(), z=159)
    return s3d.assembly("box", base, upper)


def lower_body(w=254, d=255, h=160):
    solid = s3d.box("body", w=w, d=d, h=h)
    s3d.material(solid, kind="plastic", color="#858585", roughness=0.7)
    return s3d.group("lower_body", solid)


def band_stack(w=254, d=255, h=146, recess=1.5, seam=1, first=50, second=99):
    solid = s3d.box("seam_core", w=w-recess*2, d=d-recess*2, h=h)
    for bottom, top in ((seam, first), (first+seam, second), (second+seam, h)):
        band = s3d.at(s3d.box("band", w=w, d=d, h=top-bottom), z=bottom)
        solid = s3d.join(solid, band)
    s3d.material(solid, kind="plastic", color="#858585", roughness=0.7)
    lid = s3d.at(top_panel(), z=h-1)
    return s3d.group("band_stack", solid, lid)


def top_panel(w=254, d=255, h=4, plate=1.5, strip_w=24, groove=1.5, depth=1):
    solid = s3d.box("lid", w=w, d=d, h=plate)
    strip = s3d.box("strip", w=strip_w, d=d, h=h)
    solid = s3d.join(solid, strip)
    tool = s3d.box("groove", w=groove, d=d+groove*2, h=depth+groove)
    tools = s3d.at(tool, on=s3d.grid(nx=2, px=strip_w-groove), z=h-depth)
    solid = s3d.cut(solid, tools)
    s3d.material(solid, kind="plastic", color="#858585", roughness=0.7)
    return s3d.group("top_panel", solid)
