# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_condiment_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_condiment_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_condiment_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0.8)
    lid = s3d.at(cap(), z=220)
    return s3d.assembly("bottle", body, lid)


def bottle_body(w=70, d=115, h=221.2, neck=41):
    body = s3d.loft("bottle_body",
        s3d.station(z=0, w=47, d=84, n=1.2),
        s3d.station(z=6.2, w=64, d=102, n=2.4),
        s3d.station(z=19.2, w=w, d=112, n=2.4),
        s3d.station(z=53.2, w=65, d=d, n=2.5),
        s3d.station(z=92.2, w=63, d=d, n=2.6),
        s3d.station(z=114.2, w=59, d=108, n=2.6),
        s3d.station(z=142.2, w=52, d=83, n=3),
        s3d.station(z=152.2, w=51, d=64, n=2.5),
        s3d.station(z=162.2, w=45, d=48, n=2.2),
        s3d.station(z=172, w=neck, d=neck),
        s3d.station(z=h, w=neck, d=neck))
    s3d.material(body, "glass", color="#35452a", roughness=0.3)
    return s3d.group("bottle_body_group", body)


def cap(d=41.5, h=17.8, rim=0.5):
    lid = s3d.cylinder("cap", d=d, h=h)
    s3d.fillet(lid, r=rim, edges="top")
    band = s3d.cylinder("rim", d=d+rim, h=rim*2)
    lid = s3d.join(lid, band)
    s3d.material(lid, "plastic", color="#242424", roughness=0.35)
    return s3d.group("cap_group", lid)
