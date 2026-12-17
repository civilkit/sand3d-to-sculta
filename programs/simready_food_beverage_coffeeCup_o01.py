# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_coffeeCup_o01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_coffeeCup_o01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_coffeeCup_o01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cup():
    body = s3d.at(cup_body(), x=0.63, y=-0.47, z=0)
    cap = s3d.at(lid(), x=0.63, y=-0.47, z=99.5)
    return s3d.assembly("cup", body, cap)


def cup_body(base_d=52, mouth_d=78, h=103, wall=1, floor_z=7):
    outer = s3d.revolve("cup_wall", s3d.poly([(base_d/2,0),(mouth_d/2,h),(mouth_d/2-wall,h),(base_d/2-wall,floor_z+wall),(0,floor_z+wall),(0,floor_z),(base_d/2-wall,floor_z),(base_d/2-wall,0)]))
    s3d.material(outer, "plastic", color="#eee9df")
    return s3d.group("cup_body", outer)


def lid(d=84.3, h=12.2, wall=1, hole_d=10, lip_z=6, shoulder_d=79, top_d=77):
    cap = s3d.revolve("stepped_lid", s3d.poly([(hole_d/2,h),(top_d/2,h),(shoulder_d/2,h-2),(shoulder_d/2,lip_z+1),(d/2,lip_z),(d/2-1,0),(d/2-2,0),(d/2-wall,lip_z-wall),(shoulder_d/2-wall,lip_z),(top_d/2-wall,h-wall),(hole_d/2,h-wall)]))
    s3d.material(cap, "plastic", color="#eee9df")
    return s3d.group("lid", cap)
