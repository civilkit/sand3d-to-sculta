# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def case():
    body = s3d.at(case_body(), y=2.9)
    return s3d.assembly("case", body)


def case_body(w=306.8, d=293.6, h=78, lip_h=12, step=1):
    base = s3d.box("lower_lip", w=w, d=d, h=lip_h)
    s3d.chamfer(base, d=step, edges="bottom")
    wall = s3d.at(s3d.box("case_sides", w=w, d=d, h=h-lip_h+step), z=lip_h-step)
    s3d.chamfer(wall, d=step/2, edges="side")
    s3d.join(base, wall)
    s3d.material(base, "plastic", color="#777875", roughness=0.65)
    cover = s3d.at(top_cover(), z=h-step)
    return s3d.group("case_body", base, cover)


def top_cover(w=306.8, d=293, h=6.3, panel_h=4.3, band_x=6, band_w=28, crest_w=3):
    profile = s3d.poly([(-w/2,0),(w/2,0),(w/2,panel_h),(band_x+band_w/2,panel_h),(band_x+crest_w/2,h),(band_x-crest_w/2,h),(band_x-band_w/2,panel_h),(-w/2,panel_h)])
    cover = s3d.at(s3d.extrude("cover", profile, h=d), rx=90, y=d/2)
    s3d.material(cover, "plastic", color="#80817d", roughness=0.65)
    return s3d.group("top_cover", cover)
