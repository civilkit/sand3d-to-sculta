# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_ginBottle_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_ginBottle_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_ginBottle_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    neck = s3d.at(capped_neck(), z=138.5)
    return s3d.assembly("bottle", body, neck)


def bottle_body(w=38.75, d=57.92, h=141, n=3.6):
    body = s3d.loft("bottle_glass",
        s3d.station(z=0.15, w=28, d=47, n=3),
        s3d.station(z=3, w=36, d=55, n=n),
        s3d.station(z=12, w=w, d=d, n=n),
        s3d.station(z=25, w=w, d=d, n=n),
        s3d.station(z=55, w=37, d=57, n=n),
        s3d.station(z=94, w=35, d=56, n=n),
        s3d.station(z=111, w=34, d=55, n=3.3),
        s3d.station(z=121, w=33, d=51, n=3.3),
        s3d.station(z=127, w=31, d=34, n=3.7),
        s3d.station(z=131, w=25, d=25, n=3),
        s3d.station(z=h, w=21.5, d=21.5, n=2))
    s3d.material(body, "glass", color="#394d32", roughness=0.25)
    return s3d.group("bottle_body", body)


def capped_neck(d=21.8, shaft_d=20.2, h=38.2, taper_h=8, step_z=24, groove=0.3):
    neck = s3d.revolve("capped_neck", s3d.poly([(0,0), (d/2,0), (shaft_d/2,taper_h), (shaft_d/2,step_z), (shaft_d/2-groove,step_z), (shaft_d/2-groove,step_z+groove), (shaft_d/2,step_z+groove), (shaft_d/2,h), (0,h)]))
    s3d.material(neck, "painted_metal", color="#30352b", roughness=0.35)
    return s3d.group("capped_neck", neck)
