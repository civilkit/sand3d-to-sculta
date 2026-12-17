# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body_placed = s3d.at(body(), z=0)
    neck_placed = s3d.at(neck(), z=131)
    return s3d.assembly("canister", body_placed, neck_placed)


def body(d=62.05, h=135, shoulder_z=125, top_d=55, edge=1):
    solid = s3d.revolve("body", [(0,0),(d/2-edge,0),(d/2,edge),(d/2,shoulder_z),(d/2-edge,shoulder_z+6),(top_d/2,h),(0,h)])
    s3d.material(solid, "brushed_steel", color="#888b8d")
    return s3d.group("body_group", solid)


def neck(d=53.5, h=16, ring_d=57, ring_h=1.2, pitch=3):
    solid = s3d.cylinder("neck", d=d, h=h)
    for level in range(3):
        ring = s3d.at(s3d.cylinder("neck_ring", d=ring_d, h=ring_h), z=4+level*pitch)
        solid = s3d.join(solid, ring)
    s3d.material(solid, "brushed_steel", color="#888b8d")
    upper_cylinder_placed = s3d.at(upper_cylinder(), z=13)
    return s3d.group("neck_group", solid, upper_cylinder_placed)


def upper_cylinder(d=62, h=47, foot_d=57, shoulder=5, lip_t=1.5):
    solid = s3d.revolve("upper_cylinder", [(0,0),(foot_d/2,0),(d/2,shoulder),(d/2,h),(d/2-lip_t,h),(d/2-lip_t,h-lip_t),(0,h-lip_t)])
    s3d.material(solid, "brushed_steel", color="#888b8d")
    crown_placed = s3d.at(crown(), z=45)
    return s3d.group("upper_cylinder_group", solid, crown_placed)


def crown(d=58, h=32.7, skirt_h=10, shoulder_d=46, shoulder_h=16, tip_d=14, tip_z=24, stub_d=8):
    solid = s3d.revolve("crown", [(0,0),(d/2,0),(d/2-1,skirt_h),(shoulder_d/2,shoulder_h),(tip_d/2,tip_z),(stub_d/2,h),(0,h)])
    s3d.material(solid, "brushed_steel", color="#888b8d")
    return s3d.group("crown_group", solid)
