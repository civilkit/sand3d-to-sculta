# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledDrink_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledDrink_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledDrink_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    lid = s3d.at(cap(), z=217)
    return s3d.assembly("bottle", body, lid)


def bottle_body(r=31, neck=13, h=218, ring_r=32.2, gap_d=16, gap_r=23):
    outline = s3d.poly([(0, 0), (18, 0), s3d.spline([(18, 0), (26, 9), (30.3, 26), (29, 40), (28, 49), (30, 57)]), (ring_r, 60), (ring_r, 62), (r, 64), (r, 150), (ring_r, 151), s3d.spline([(ring_r, 151), (30, 159), (23, 174), (15, 190), (neck, 197)]), (neck, 213), (15, 214), (15, 216), (neck, h), (0, h)])
    body = s3d.revolve("bottle_skin", outline)
    gaps = s3d.at(s3d.sphere("base_recess", d=gap_d), on=s3d.ring(n=5, r=gap_r, start=54), z=-6)
    body = s3d.cut(body, gaps)
    s3d.material(body, "plastic", color="#267b39")
    return s3d.group("bottle_body", body)


def cap(w=27, h=14.1, corner=3, rounding=1):
    lid = s3d.extrude("closure", s3d.polygon(n=8, d=w), h=h)
    s3d.fillet(lid, r=rounding)
    s3d.material(lid, "plastic", color="#d82424")
    return s3d.group("cap", lid)
