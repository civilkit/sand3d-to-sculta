# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_vodkaBottle_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_vodkaBottle_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_vodkaBottle_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    return s3d.assembly("bottle", body)


def bottle_body(w=41.63, d=64.65, h=124, n=2.9, neck=27):
    body = s3d.loft("bottle_body", s3d.station(z=0, w=35, d=58, n=n), s3d.station(z=2, w=39, d=62, n=n), s3d.station(z=5, w=w, d=d, n=n), *[s3d.station(z=z, w=w, d=d, n=n) for z in range(10, 81, 10)], s3d.station(z=92, w=41, d=63, n=n), s3d.station(z=98, w=38, d=58, n=n), s3d.station(z=104, w=33, d=42, n=2.7), s3d.station(z=108, w=30, d=33, n=2.4), s3d.station(z=115, w=neck, d=neck), s3d.station(z=h, w=neck, d=neck))
    s3d.material(body, kind="plastic", color="#eee7d8")
    lid = s3d.at(cap(), z=123)
    return s3d.group("bottle_body", body, lid)


def cap(d=31, h=16.8, groove=0.8, rim=0.7):
    core = s3d.cylinder("cap_core", d=d-2*groove, h=h)
    top = s3d.at(s3d.cylinder("cap_top", d=d, h=4), z=h-4)
    s3d.fillet(top, r=rim)
    band = s3d.cylinder("cap_band", d=d, h=2)
    s3d.fillet(band, r=rim)
    middle = s3d.at(s3d.copy(band), z=5)
    upper = s3d.at(s3d.copy(band), z=9)
    core = s3d.join(core, top, band, middle, upper)
    s3d.material(core, kind="plastic", color="#383b35")
    return s3d.group("cap", core)
