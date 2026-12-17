# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_ketchup_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_ketchup_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_ketchup_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def squeeze_bottle():
    body = s3d.at(bottle_body(), z=0)
    cap = s3d.at(nozzle_base(), z=157)
    return s3d.assembly("squeeze_bottle", body, cap)


def bottle_body(d=55.2, h=158, wall=1.4, edge=2, neck=37):
    r = d / 2
    solid = s3d.revolve("bottle", s3d.poly(pts=[(0, 0), (r-edge, 0), (r, edge), (r, h-edge-1), (r-edge, h-1), (neck/2, h), (neck/2-wall, h), (r-wall-edge, h-wall-1), (r-wall, h-wall-edge-1), (r-wall, edge+wall), (r-wall-edge, wall), (0, wall)]))
    s3d.material(solid, kind="plastic", color="#e6dfc9")
    return s3d.group("bottle_body", solid)


def nozzle_base(d=37, h=11, wall=1.4, lip=0.6):
    r = d/2
    solid = s3d.revolve("cap", s3d.poly(pts=[(r-wall, 0), (r, 0), (r, h-lip), (r-lip, h), (0, h), (0, h-wall), (r-wall, h-wall)]))
    s3d.material(solid, kind="plastic", color="#e6dfc9")
    tip = s3d.at(tapered_tip(), z=h-0.2)
    return s3d.group("nozzle_base", solid, tip)


def tapered_tip(d=9, h=22.3, end_d=3.8, collar=0.4):
    r = d/2
    end = end_d/2
    solid = s3d.cone("tip", d=d, h=h, d2=end_d)
    for fraction in (0.08, 0.32, 0.64):
        radius = r + (end-r)*fraction
        ring = s3d.at(s3d.cone("collar", d=2*(radius+collar), h=collar, d2=2*radius), z=h*fraction)
        solid = s3d.join(solid, ring)
    s3d.material(solid, kind="plastic", color="#e6dfc9")
    return s3d.group("tapered_tip", solid)
