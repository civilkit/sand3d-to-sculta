# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_baguette_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_baguette_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_baguette_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def weathered_body():
    body = s3d.at(bowed_body(), x=0, y=-7.7)
    return s3d.assembly("weathered_body", body)


def bowed_body(w=50, d=343.8, h=40, end_w=36, end_h=15, n=2.3, taper=-0.2):
    sections = [
        s3d.station(z=-d/2, w=end_w/2, d=end_h/2, y=-end_h),
        s3d.station(z=-168, w=end_w, d=end_h, y=-end_h, taper=taper),
        s3d.station(z=-146, w=60, d=33, y=-19, n=n, taper=-0.4),
        s3d.station(z=-119, w=w, d=h, y=-23, n=n, taper=taper),
        s3d.station(z=-46, w=w, d=h, y=-22, n=n, taper=taper),
        s3d.station(z=16, w=w, d=h, y=-22, n=n, taper=taper),
        s3d.station(z=90, w=54, d=h, y=-22, x=2, n=n, taper=taper),
        s3d.station(z=138, w=54, d=34, y=-21, x=-3, n=n, taper=taper),
        s3d.station(z=159, w=40, d=25, y=-20, x=-3, taper=taper),
        s3d.station(z=d/2, w=2, d=2, y=-24)
    ]
    solid = s3d.at(s3d.loft("body", *sections), rx=-90)
    s3d.material(solid, "oak", color="#a89880")
    return s3d.group("bowed_body", solid)
