# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_condiment_ketchup_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_condiment_ketchup_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_condiment_ketchup_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def container():
    body_placed = s3d.at(body(), z=24)
    return s3d.assembly("container", body_placed)


def body(w=45.34, d=73.62, h=121.2, base=24):
    skin = s3d.loft("body", s3d.station(z=0, w=34, d=39, n=2.6), s3d.station(z=9, w=43, d=59, n=3.1), s3d.station(z=20, w=44, d=71, n=2.7), s3d.station(z=36, w=40, d=69, n=2.9), s3d.station(z=60, w=39, d=62, n=3.8), s3d.station(z=83, w=40, d=69, n=2.9), s3d.station(z=102, w=w, d=d, n=2.8), s3d.station(z=116, w=41, d=68, n=3), s3d.station(z=h, w=35, d=61, n=3))
    s3d.material(skin, "plastic", color="#777978")
    cap = s3d.at(bottom_cap(), z=-base)
    return s3d.group("body_group", skin, cap)


def bottom_cap(d=42, h=25, r=1.2):
    cap = s3d.cylinder("cap", d=d, h=h)
    cap = s3d.fillet(cap, r=r)
    s3d.material(cap, "plastic", color="#666867")
    return s3d.group("bottom_cap_group", cap)