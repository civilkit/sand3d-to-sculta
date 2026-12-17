# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_coffeeCup_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_coffeeCup_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_coffeeCup_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tumbler():
    body = s3d.at(cup_body(), z=0)
    cap = s3d.at(lid(), z=94)
    return s3d.assembly("tumbler", body, cap)


def cup_body(h=96, base_r=19, foot_r=21, shoulder_r=24, band_r=29, neck_r=30):
    profile = [(0,0),(base_r,0),(foot_r,2),(shoulder_r,26),(shoulder_r+1,28),(band_r,69.5),(band_r,70.5),(band_r-0.7,71),(neck_r,h),(0,h)]
    body = s3d.revolve("cup", profile=s3d.poly(profile))
    s3d.material(body, kind="plastic", color="#353638", roughness=0.55)
    return s3d.group("cup_body", body)


def lid(h=15.2, outer_r=32.37, lip_r=29.5, inner_r=25, crown_r=6):
    profile = [(0,0),(outer_r-1,0),(outer_r,2),(outer_r-0.3,3.5),(outer_r-1.3,4.5),(outer_r-0.8,5),(outer_r-1.5,7),(lip_r,8),(lip_r,h-1),(lip_r-1,h),(inner_r+1,h),(inner_r, h-1),(inner_r-1,11),(20,12.5),(crown_r,h),(0,h)]
    cap = s3d.revolve("lid", profile=s3d.poly(profile))
    s3d.material(cap, kind="plastic", color="#292a2c", roughness=0.45)
    return s3d.group("lid", cap)
