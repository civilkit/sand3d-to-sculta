# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-disinfectant_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "disinfectant_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/disinfectant_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body_placed = s3d.at(body(), z=0)
    stem_band_placed = s3d.at(stem_band(), z=68.5)
    return s3d.assembly("bottle", body_placed, stem_band_placed)


def body(d=30, h=68.6, shoulder_r=2, base_r=0.8):
    solid = s3d.cylinder("body", d=d, h=h)
    solid = s3d.fillet(solid, r=shoulder_r, edges="top")
    solid = s3d.fillet(solid, r=base_r, edges="bottom")
    s3d.material(solid, kind="plastic", color="#e4dfd5", roughness=0.4)
    return s3d.group("body_group", solid)


def stem_band(d=21.2, top_d=20, h=16):
    solid = s3d.cone("stem_band", d=d, d2=top_d, h=h)
    s3d.material(solid, kind="plastic", color="#dad6ce", roughness=0.45)
    upper_stem_placed = s3d.at(upper_stem(), z=15.5)
    return s3d.group("stem_band_group", solid, upper_stem_placed)


def upper_stem(d=20, top_d=18.8, h=26.6, rim_r=0.3):
    solid = s3d.cone("upper_stem", d=d, d2=top_d, h=h)
    solid = s3d.fillet(solid, r=rim_r, edges="top")
    s3d.material(solid, kind="plastic", color="#e4dfd5", roughness=0.35)
    return s3d.group("upper_stem_group", solid)
