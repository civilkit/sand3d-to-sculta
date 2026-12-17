# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), x=0.8415, y=0.2801, z=0)
    return s3d.assembly("bottle", body)


def bottle_body(h=312, radius=44.65, foot_d=28):
    outline = s3d.poly([(0, 5), (30, 5), s3d.spline([(30, 5), (42, 20), (42.5, 58), (42, 118), (41, 159), (42, 196), (radius, 229), (41, 263), (30.5, 286), (16, 306), (15, h)]), (0, h)])
    body = s3d.revolve("bottle_body", outline)
    feet = s3d.at(rounded_foot(d=foot_d), on=s3d.ring(n=5, r=foot_d))
    body = s3d.join(body, feet)
    s3d.material(body, "plastic", color="#279449")
    collar = s3d.at(neck_collar(), x=0, y=0, z=h-1)
    cap = s3d.at(bottle_cap(), x=0, y=0, z=h+1)
    return s3d.group("bottle_body", body, collar, cap)


def rounded_foot(d=28, h=16):
    return s3d.loft("rounded_foot", s3d.station(z=0, w=d/2, d=d/2), s3d.station(z=h/2, w=d, d=d), s3d.station(z=h, w=d/2, d=d/2))


def neck_collar(d=37, h=2):
    collar = s3d.cylinder("neck_collar", d=d, h=h)
    s3d.material(collar, "plastic", color="#279449")
    return s3d.group("neck_collar", collar)


def bottle_cap(d=33.5, h=27):
    cap = s3d.cylinder("bottle_cap", d=d, h=h)
    s3d.material(cap, "plastic", color="#e5e7df")
    return s3d.group("bottle_cap", cap)
