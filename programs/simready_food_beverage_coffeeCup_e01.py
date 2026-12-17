# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_coffeeCup_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_coffeeCup_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_coffeeCup_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tumbler():
    body_placed = s3d.at(body(), x=1, y=1)
    return s3d.assembly("tumbler", body_placed)


def body(base_d=56, top_d=76, h=146, lid_z=144.7):
    solid = s3d.cone("cup", d=base_d, d2=top_d, h=h)
    s3d.material(solid, kind="plastic", color="#424b53")
    lid_placed = s3d.at(lid(), z=lid_z)
    return s3d.group("body_group", solid, lid_placed)


def lid(d=82, h=17, shoulder_d=74, rim_d=70, recess_d=58, lip_h=8, floor_h=9.3):
    solid = s3d.revolve("lid", profile=s3d.poly([(0,0), (shoulder_d/2,0), (d/2,1.3), (d/2,lip_h-1), (shoulder_d/2,lip_h), (rim_d/2,h), (recess_d/2,h), (recess_d/2,floor_h), (0,floor_h)]))
    s3d.material(solid, kind="plastic", color="#30353a")
    return s3d.group("lid_group", solid)
