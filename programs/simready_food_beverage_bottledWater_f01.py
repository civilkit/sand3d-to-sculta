# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    return s3d.assembly("bottle", body)


def bottle_body(h=151.2, radius=31, waist=28, neck=12, groove_z=82, pitch=11.5, groove=2.6, neck_ring=1.4, ring_z=147.5, ring_pitch=3):
    profile = s3d.poly([(0, 0), (23, 0), s3d.spline([(23, 0), (28, 4), (radius, 14), (waist, 60), (radius, 79)]), (radius, 113), s3d.spline([(radius, 113), (28, 122), (18, 133), (14, 140), (neck, 147)]), (neck, h), (0, h)])
    body = s3d.revolve("bottle_skin", profile)
    for i in range(3):
        tool = s3d.at(s3d.torus("ring_groove", d=radius*2, d_wire=groove), z=groove_z+i*pitch-groove/2)
        body = s3d.cut(body, tool)
    for i in range(2):
        bead = s3d.at(s3d.torus("neck_ring", d=neck*2+neck_ring, d_wire=neck_ring), z=ring_z+i*ring_pitch-neck_ring/2)
        body = s3d.join(body, bead)
    s3d.material(body, kind="plastic", color="#d6e7ed")
    closure = s3d.at(cap(), z=150.2)
    return s3d.group("bottle_body", body, closure)


def cap(d=24, h=15, rounding=1):
    lid = s3d.cylinder("cap", d=d, h=h)
    lid = s3d.fillet(lid, r=rounding, edges="top")
    s3d.material(lid, kind="plastic", color="#2968a0")
    return s3d.group("cap", lid)
