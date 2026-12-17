# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banded_box():
    base_placed = s3d.at(base(), x=0.1, y=1.4)
    band_stack_placed = s3d.at(band_stack(), x=0.1, y=1.4, z=88)
    return s3d.assembly("banded_box", base_placed, band_stack_placed)


def base(w=201.8, d=203.7, h=88.5, r=2):
    solid = s3d.extrude("base", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.fillet(solid, r=0.7, edges="bottom")
    s3d.material(solid, kind="plastic", color="#dedbd4", roughness=0.45)
    return s3d.group("base_group", solid)


def band_stack(w=201.8, d=203.7, h=116.5, pitch=28.5, seam=0.6, r=2, inset=1.2):
    core = s3d.box("recessed_core", w=w-inset*2, d=d-inset*2, h=h-inset)
    for i in range(4):
        height = pitch-seam if i < 3 else h-pitch*i-seam
        band = s3d.extrude("band", s3d.rect(w=w, d=d, r=r), h=height)
        s3d.fillet(band, r=seam/2, edges="top bottom")
        band = s3d.at(band, z=i*pitch+seam)
        core = s3d.join(core, band)
    s3d.material(core, kind="plastic", color="#dedbd4", roughness=0.45)
    return s3d.group("band_stack_group", core)
