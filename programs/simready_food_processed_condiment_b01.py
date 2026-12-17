# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_condiment_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_condiment_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_condiment_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    cap = s3d.at(bottle_cap(), z=150.6)
    return s3d.assembly("bottle", body, cap)


def bottle_body(w=61, d=101, h=152, n=2.1):
    body = s3d.loft("body",
        s3d.station(z=0, w=38, d=57, n=n),
        s3d.station(z=8, w=49, d=79, n=n),
        s3d.station(z=23, w=57, d=96, n=n),
        s3d.station(z=39, w=w, d=d, n=n),
        s3d.station(z=55, w=59, d=96, n=n),
        s3d.station(z=77, w=54, d=86, n=n),
        s3d.station(z=98, w=55, d=89, n=n),
        s3d.station(z=119, w=57, d=100, n=n),
        s3d.station(z=135, w=52, d=91, n=n),
        s3d.station(z=145, w=44, d=63, n=n),
        s3d.station(z=h, w=43, d=49, n=n))
    s3d.material(body, kind="plastic", color="#eee9df")
    return s3d.group("bottle_body", body)


def bottle_cap(d=51, h=27.2, band_h=2, rim_d=53, neck_h=9, edge=2):
    band = s3d.cylinder("neck_ring", d=rim_d, h=band_h)
    neck = s3d.at(s3d.cylinder("neck", d=d, h=neck_h), z=band_h/2)
    lid = s3d.at(s3d.cylinder("lid", d=d, h=h-neck_h), z=neck_h)
    s3d.fillet(lid, r=edge, edges="top")
    s3d.fillet(lid, r=edge/4, edges="bottom")
    cap = s3d.join(band, neck, lid)
    s3d.material(cap, kind="plastic", color="#294e70")
    return s3d.group("bottle_cap", cap)
