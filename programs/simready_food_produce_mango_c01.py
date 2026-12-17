# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(rounded_body(), x=-1.5, y=-2.8)
    return s3d.assembly("pebble", body)


def rounded_body(w=99, d=123, h=86.61, taper=-0.12, n=2.08):
    body = s3d.loft("stone", s3d.station(z=0, w=2, d=2, y=7.8), s3d.station(z=2, w=34, d=37, y=5.8), s3d.station(z=12, w=72, d=89, y=1.8, taper=taper, n=n), s3d.station(z=25, w=93, d=114, y=-1, taper=taper, n=n), s3d.station(z=39, w=w, d=d, x=-0.5, y=-2.2, taper=taper, n=n), s3d.station(z=61, w=89, d=109, x=-0.5, y=1.8, taper=taper, n=n), s3d.station(z=67, w=80, d=100, y=3.8, taper=taper, n=n), s3d.station(z=78, w=55, d=69, y=4.8, n=2.2, taper=taper), s3d.station(z=84, w=32, d=39, x=2.5, y=5.8), s3d.station(z=h, w=2, d=2, y=5.8))
    body = s3d.at(body, rz=5)
    s3d.material(body, "concrete", color="#a49b88")
    return s3d.group("rounded_body", body)
