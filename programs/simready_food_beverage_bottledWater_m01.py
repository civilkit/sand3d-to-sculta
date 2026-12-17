# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_m01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_m01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_m01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    lid = s3d.at(cap(), z=189)
    return s3d.assembly("bottle", body, lid)


def bottle_body(r=32.45, neck_r=13, h=190, pitch=10.5, groove=1.3):
    base = [(0, 9), (22, 3), (28, 6), (r, 14)]
    ribs = []
    for i in range(4):
        z = 16 + i * pitch
        ribs.extend([(r, z), (r-groove, z+pitch/2), (r, z+pitch)])
    upper = [(r-groove, 60), (27, 74), (r-groove, 97), (r, 99), (r-groove, 102), (r, 107), (r, 151), (30, 160), (24, 170), (neck_r, 185), (neck_r, h)]
    outline = s3d.poly([(0, 9), s3d.spline(base + ribs + upper), (0, h)])
    skin = s3d.revolve("bottle_skin", outline)
    s3d.material(skin, "plastic", color="#d6e8ed")
    return s3d.group("bottle_body", skin)


def cap(r=14.5, h=15, edge=1, step_r=13.2, step_h=2):
    lid = s3d.cylinder("lid", d=r*2, h=h)
    s3d.fillet(lid, r=edge, edges="top")
    step = s3d.at(s3d.cylinder("neck_step", d=step_r*2, h=step_h*2), z=-step_h)
    s3d.join(lid, step)
    s3d.material(lid, "plastic", color="#2877af")
    return s3d.group("cap", lid)