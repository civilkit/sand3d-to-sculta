# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bagel_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bagel_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bagel_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def dough_ring():
    body = s3d.at(ring_body(), x=0.2, y=1.3, z=0.1)
    return s3d.assembly("dough_ring", body)


def ring_body(w=96.9, d=109.9, h=30.7, step=5, hole_w=20, hole_d=28, hole_x=-4, hole_y=4, outline=1.8):
    body = s3d.loft("dough", s3d.station(z=1, w=80, d=94, n=outline), s3d.station(z=step, w=94, d=108, n=outline), s3d.station(z=step*2, w=w, d=d, n=outline), s3d.station(z=step*3, w=96, d=107, n=outline), s3d.station(z=step*4, w=93, d=103, n=outline), s3d.station(z=step*5, w=80, d=77, y=-9, n=outline), s3d.station(z=h, w=40, d=24, y=-23, n=outline))
    opening = s3d.loft("opening", s3d.station(z=-h, w=hole_w*2, d=hole_d*2, x=hole_x, y=hole_y), s3d.station(z=1, w=32, d=44, x=hole_x, y=hole_y), s3d.station(z=step*2, w=hole_w, d=hole_d, x=hole_x, y=hole_y), s3d.station(z=step*4, w=hole_w*1.3, d=hole_d*1.3, x=hole_x, y=hole_y), s3d.station(z=h*2, w=w, d=d, x=hole_x, y=hole_y))
    body = s3d.cut(body, opening)
    s3d.material(body, "rubber", color="#b57a3c")
    return s3d.group("ring_body", body)
