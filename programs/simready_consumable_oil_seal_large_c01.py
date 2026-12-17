# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_oil_seal_large_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_oil_seal_large_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_oil_seal_large_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def seat_ring():
    body = s3d.at(annular_body(), x=0, y=0, z=0)
    return s3d.assembly("seat_ring", body)


def annular_body(outer_r=35.5, rim_h=6, peak_h=8.468, bore_r=20.7, crest_r=25, recess_r=29, recess_h=4.8, under_r=27, under_h=3.5, lip_r=33, lip_h=1):
    profile = s3d.poly([(outer_r, 0), (outer_r, rim_h-0.5), (outer_r-0.5, rim_h), (recess_r+1, rim_h), (recess_r+1, recess_h), (recess_r, recess_h), (recess_r-0.5, rim_h), (crest_r, peak_h), (bore_r, rim_h), (bore_r, 2), (under_r-1, 0), (under_r, 0), (under_r, under_h), (lip_r+1, under_h), (lip_r+1, under_h-0.5), (lip_r, under_h-0.5), (lip_r, lip_h), (outer_r-0.5, 0)])
    ring = s3d.revolve("ring", profile)
    s3d.material(ring, "steel", color="#808080")
    return s3d.group("annular_body", ring)
