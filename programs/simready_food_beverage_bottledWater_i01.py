# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    cap = s3d.at(bottle_cap(), z=185)
    return s3d.assembly("bottle", body, cap)


def bottle_body(h=188, foot_d=16, foot_r=20, neck_r=14, waist_r=28):
    outline = s3d.poly([(0, 4), (20, 4), s3d.spline([(20, 4), (28, 9), (30.7, 42), (30, 65), (waist_r, 87), (30.5, 112), (30.5, 145), (28.5, 154), (25.5, 162), (17, 177), (neck_r, 184), (neck_r, h)]), (0, h)])
    body = s3d.revolve("body", outline)
    feet = s3d.at(s3d.sphere("base_lobes", d=foot_d), on=s3d.ring(n=6, r=foot_r, start=12))
    body = s3d.join(body, feet)
    s3d.material(body, kind="plastic", color="#dedee3")
    return s3d.group("bottle_body", body)


def bottle_cap(d=29, h=20.8, collar_d=29.5, collar_h=1.5, edge=0.6):
    cap = s3d.cylinder("cap", d=d, h=h)
    cap = s3d.fillet(cap, r=edge)
    collar = s3d.cylinder("collar", d=collar_d, h=collar_h)
    cap = s3d.join(cap, collar)
    s3d.material(cap, kind="plastic", color="#eeeeee")
    return s3d.group("bottle_cap", cap)
