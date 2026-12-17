# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_coffeeCup_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_coffeeCup_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_coffeeCup_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def takeaway_cup():
    body = s3d.at(cup_body(), x=0.5, y=-0.6, z=0)
    cap = s3d.at(lid(), x=-0.3, y=-0.6, z=102)
    return s3d.assembly("takeaway_cup", body, cap)


def cup_body(base_d=52, top_d=78, h=104, wall=1.2, bottom=7):
    profile = s3d.poly([(base_d/2, 0), (top_d/2, h), (top_d/2-wall, h), (base_d/2-wall, bottom+wall), (0, bottom+wall), (0, bottom), (base_d/2-wall, bottom), (base_d/2-wall, 0)])
    body = s3d.revolve("paper_cup", profile)
    s3d.material(body, kind="plastic", color="#eee9df")
    return s3d.group("cup_body", body)


def lid(d=85, h=15, rim_h=5, shoulder_d=78, crown_d=72, recess_d=56, recess_depth=3, wall=1.2):
    profile = s3d.poly([(d/2-wall, 0), (d/2, wall), (d/2, rim_h-wall), (d/2-wall, rim_h), (shoulder_d/2, rim_h+wall), (crown_d/2, h), (recess_d/2, h), (recess_d/2-wall, h-recess_depth), (0, h-recess_depth), (0, h-recess_depth-wall), (recess_d/2, h-recess_depth-wall), (recess_d/2+wall, h-wall), (crown_d/2-wall, h-wall), (shoulder_d/2-wall, rim_h), (d/2-wall, rim_h-wall)])
    cap = s3d.revolve("lid_shell", profile)
    s3d.material(cap, kind="plastic", color="#292929")
    return s3d.group("lid", cap)
