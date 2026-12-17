# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_vodkaBottle_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_vodkaBottle_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_vodkaBottle_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    cap = s3d.at(closure(), z=138)
    return s3d.assembly("bottle", body, cap)


def bottle_body(h=139, neck_r=7.2, foot_r=20.325):
    outline = s3d.poly([(0, 0), (18.5, 0), s3d.spline([(18.5, 0), (19.8, 2), (foot_r, 5), (foot_r, 10), (19, 15), (18.5, 20)]), (20, 103), s3d.spline([(20, 103), (19.8, 108), (18.5, 111), (14, 116), (9, 121), (neck_r, 125)]), (neck_r, h), (0, h)])
    body = s3d.revolve("glass_bottle", outline)
    s3d.material(body, "glass", color="#254b27", roughness=0.25)
    return s3d.group("bottle_body", body)


def closure(d=15, h=17, groove=0.2, band=1):
    r = d / 2
    profile = s3d.poly([(0, 0), (r, 0), (r, h-band*3), (r-groove, h-band*3), (r-groove, h-band*2), (r, h-band*2), (r, h-band), (r-groove, h), (0, h)])
    cap = s3d.revolve("closure_shell", profile)
    s3d.material(cap, "painted_metal", color="#25211d", roughness=0.4)
    return s3d.group("closure", cap)
