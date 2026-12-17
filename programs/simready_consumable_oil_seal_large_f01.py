# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_oil_seal_large_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_oil_seal_large_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_oil_seal_large_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bearing():
    body = s3d.at(ring_body(), x=0, y=0, z=0)
    return s3d.assembly("bearing", body)


def ring_body(outer_r=18.7, bore_r=10.8, h=6.567, rim_h=6.1, groove_r=15.0, lip_r=14.2, back_r=13.7, back_outer_r=17.7, web_z=3.7, bevel=0.2):
    profile = s3d.poly([(outer_r-bevel,0), (outer_r,bevel), (outer_r,rim_h-bevel), (outer_r-bevel,rim_h), (groove_r+bevel,rim_h), (groove_r, rim_h-bevel), (groove_r,4.9), (lip_r+bevel,4.9), (lip_r,h), (lip_r-bevel,h), (lip_r-1.1,5.8), (bore_r+bevel,5.8), (bore_r,5.6), (bore_r,1.5), (back_r-bevel,0), (back_r,bevel), (back_r,web_z), (back_outer_r,web_z), (back_outer_r,0.6), (outer_r-bevel,0)])
    body = s3d.revolve("bearing_races", profile)
    s3d.material(body, kind="steel", color="#77797b", roughness=0.32)
    return s3d.group("ring_body", body)
