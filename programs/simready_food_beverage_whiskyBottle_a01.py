# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_whiskyBottle_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_whiskyBottle_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_whiskyBottle_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    lid = s3d.at(cap(), z=180)
    return s3d.assembly("bottle", body, lid)


def bottle_body(w=56.29, d=132.8, h=180, neck_d=38):
    body = s3d.loft("body",
        s3d.station(z=0, w=54, d=101, n=8),
        s3d.station(z=3, w=w, d=104, n=8),
        s3d.station(z=19, w=w, d=109, n=8),
        s3d.station(z=57, w=w, d=118, n=8),
        s3d.station(z=84, w=w, d=124, n=8),
        s3d.station(z=123, w=w, d=131, n=8),
        s3d.station(z=135, w=w, d=d, n=8),
        s3d.station(z=145, w=w, d=117, n=6.8),
        s3d.station(z=151, w=50, d=95, n=3.3),
        s3d.station(z=156, w=neck_d, d=neck_d, n=2))
    neck = s3d.at(s3d.cylinder("neck", d=neck_d, h=h-151), z=151)
    body = s3d.join(body, neck)
    s3d.material(body, kind="glass", color="#344f35", roughness=0.25)
    return s3d.group("bottle_body", body)


def cap(d=43, h=51.8, rim=2):
    lid = s3d.cylinder("cap", d=d, h=h)
    lid = s3d.fillet(lid, r=rim, edges="top")
    s3d.material(lid, kind="plastic", color="#242424", roughness=0.3)
    return s3d.group("cap", lid)
