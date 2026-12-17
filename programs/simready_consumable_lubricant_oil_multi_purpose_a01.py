# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_lubricant_oil_multi_purpose_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_lubricant_oil_multi_purpose_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_lubricant_oil_multi_purpose_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body_placed = s3d.at(body(), z=0)
    neck_placed = s3d.at(neck(), z=160)
    return s3d.assembly("bottle", body_placed, neck_placed)


def body(w=48, d=101, h=165, rim_w=51.51, rim_d=104.2, rim_h=2):
    solid = s3d.extrude("body", s3d.rect(w=w, d=d, r=w/2), h=h-rim_h)
    bottom = s3d.extrude("bottom_rim", s3d.rect(w=rim_w, d=rim_d, r=rim_w/2), h=rim_h)
    top = s3d.at(s3d.extrude("top_rim", s3d.rect(w=rim_w, d=rim_d, r=rim_w/2), h=rim_h), z=h-rim_h)
    solid = s3d.join(solid, bottom, top)
    s3d.material(solid, "steel", color="#858585", roughness=0.5)
    return s3d.group("body_group", solid)


def neck(w=38, h=85, stem_d=11, tip_z=87):
    solid = s3d.loft("shoulder_stem",
        s3d.station(z=0, w=w, d=w),
        s3d.station(z=12, w=34, d=35),
        s3d.station(z=25, w=29, d=31),
        s3d.station(z=32, w=26, d=26),
        s3d.station(z=39, w=19, d=19),
        s3d.station(z=46, w=14, d=14),
        s3d.station(z=53, w=13, d=13),
        s3d.station(z=h, w=stem_d, d=stem_d),
        s3d.station(z=tip_z+1, w=stem_d, d=stem_d))
    s3d.material(solid, "steel", color="#858585", roughness=0.5)
    tip_placed = s3d.at(tip(), z=tip_z)
    return s3d.group("neck_group", solid, tip_placed)


def tip(d=13, h=25.4, lip_d=14, lip_h=1.2, end_d=12):
    solid = s3d.cone("tip", d=d, h=h, d2=end_d)
    lip = s3d.cylinder("lip", d=lip_d, h=lip_h)
    solid = s3d.join(solid, lip)
    s3d.material(solid, "steel", color="#858585", roughness=0.5)
    return s3d.group("tip_group", solid)
