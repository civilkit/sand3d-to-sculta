# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_oil_seal_large_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_oil_seal_large_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_oil_seal_large_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def seal_ring():
    body = s3d.at(annular_body(), x=0.189, y=0.249, z=-0.735)
    return s3d.assembly("seal_ring", body)


def annular_body(outer_r=28.3, bore_r=18.3, upper_bore_r=18.5, heel_r=21, crest_r=21.5, crest_outer_r=22.2, collar_foot_r=23, ledge_inner_r=24, ledge_outer_r=27.5, relief_inner_r=22.3, relief_outer_r=27, lip_r=26.5, height=8.466, bore_bottom_z=1.7, bore_top_z=5.7, collar_foot_z=4.7, ledge_inner_z=6.4, ledge_outer_z=6.1, rim_top_z=5.5, base_z=0.7, lip_z=1.5, relief_z=3.4, groove_bottom_z=2, groove_top_z=3, groove_depth=0.2):
    profile = [(heel_r, 0), (bore_r, bore_bottom_z), (upper_bore_r, bore_top_z), (crest_r, height), (crest_outer_r, height), (collar_foot_r, collar_foot_z), (ledge_inner_r, collar_foot_z), (ledge_inner_r, ledge_inner_z), (ledge_outer_r, ledge_outer_z), (outer_r, rim_top_z), (outer_r, groove_top_z), (outer_r-groove_depth, groove_top_z), (outer_r-groove_depth, groove_bottom_z), (outer_r, groove_bottom_z), (outer_r, base_z), (lip_r, base_z), (lip_r, lip_z), (relief_outer_r, lip_z), (relief_outer_r, relief_z), (relief_inner_r, relief_z), (relief_inner_r, base_z)]
    body = s3d.revolve("moulded_ring", profile)
    s3d.material(body, "rubber", color="#555555")
    return s3d.group("annular_body", body)
