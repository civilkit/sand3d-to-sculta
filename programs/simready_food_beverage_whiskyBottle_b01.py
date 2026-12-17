# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_whiskyBottle_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_whiskyBottle_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_whiskyBottle_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    return s3d.assembly("bottle", body)


def bottle_body(base_w=77, foot_z=3, foot_w=85, flare_z=15, flare_w=86.65, lower_z=40, lower_w=83.5, waist_z=87, waist_w=82.5, upper_z=141, upper_w=84.5, shoulder_z=156, shoulder_w=86.65, slope_z=164, slope_w=81, blend_z=175, blend_w=57, neck_z=186, neck_w=39, stem_z=199, stem_w=35, h=240, mouth_w=29):
    body = s3d.loft("glass_body",
        s3d.station(z=0, w=base_w, d=base_w, n=8),
        s3d.station(z=foot_z, w=foot_w, d=foot_w, n=7.2),
        s3d.station(z=flare_z, w=flare_w, d=flare_w, n=6.6),
        s3d.station(z=lower_z, w=lower_w, d=lower_w, n=6.4),
        s3d.station(z=waist_z, w=waist_w, d=waist_w, n=6.3),
        s3d.station(z=upper_z, w=upper_w, d=upper_w, n=6.4),
        s3d.station(z=shoulder_z, w=shoulder_w, d=shoulder_w, n=6.6),
        s3d.station(z=slope_z, w=slope_w, d=slope_w, n=6),
        s3d.station(z=blend_z, w=blend_w, d=blend_w, n=3.8),
        s3d.station(z=neck_z, w=neck_w, d=neck_w, n=2.5),
        s3d.station(z=stem_z, w=stem_w, d=stem_w, n=2.1),
        s3d.station(z=h, w=mouth_w, d=mouth_w, n=2))
    s3d.material(body, "glass", color="#35412a", roughness=0.25)
    closure = s3d.at(cap(), z=239)
    return s3d.group("bottle_body", body, closure)


def cap(d=32, h=31.2, rim=1.5, step=0.7):
    closure = s3d.cylinder("closure", d=d, h=h)
    closure = s3d.fillet(closure, r=rim, edges="top")
    closure = s3d.chamfer(closure, d=step, edges="bottom")
    s3d.material(closure, "plastic", color="#252521", roughness=0.35)
    return s3d.group("cap", closure)
