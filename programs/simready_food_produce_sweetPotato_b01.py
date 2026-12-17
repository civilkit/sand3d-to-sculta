# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_sweetPotato_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_sweetPotato_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_sweetPotato_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def weathered_form():
    body = s3d.at(rounded_body(), x=0, y=0, z=0)
    return s3d.assembly("weathered_form", body)


def rounded_body(n=1.95, taper=0.25, recess_d=28):
    body = s3d.loft("body",
        s3d.station(z=-80, w=2, d=4, y=33, n=n),
        s3d.station(z=-76, w=27, d=28, y=33, n=n, taper=taper),
        s3d.station(z=-62, w=50, d=47, y=32, n=n, taper=taper),
        s3d.station(z=-40, w=65, d=57, y=30, n=n, taper=taper),
        s3d.station(z=-2, w=66, d=54, y=29, n=n, taper=taper),
        s3d.station(z=39, w=62, d=56, y=29, n=n, taper=taper),
        s3d.station(z=53, w=64, d=45, y=25, n=n),
        s3d.station(z=60, w=59, d=34, y=20, n=n),
        s3d.station(z=69, w=30, d=14, y=20, n=n))
    body = s3d.at(body, x=-1, rx=90)
    recess = s3d.at(s3d.sphere("end_recess", d=recess_d), y=-76, z=11)
    body = s3d.cut(body, recess)
    s3d.material(body, "ceramic", color="#dedbd3")
    return s3d.group("rounded_body", body)
