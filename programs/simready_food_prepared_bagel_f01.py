# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bagel_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bagel_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bagel_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ring():
    part = s3d.at(rounded_ring(), x=0.7, y=0.2)
    return s3d.assembly("ring", part)


def rounded_ring(w=88.4, d=99.3, h=28.3, hole_w=19, hole_d=26, hx=-3, hy=1, low=1, mid=10, shoulder=20, crown=24, n=1.9):
    outer = s3d.loft("crown", s3d.station(z=low, w=70, d=82, x=-hx, n=n), s3d.station(z=5, w=86, d=97, n=n), s3d.station(z=mid, w=w, d=d, n=n), s3d.station(z=16, w=86, d=96, y=-low, n=n), s3d.station(z=shoulder, w=81, d=86, y=hx, n=n), s3d.station(z=crown, w=73, d=67, x=low+low, y=-11, n=n), s3d.station(z=hole_d, w=62, d=40, x=4, y=-shoulder), s3d.station(z=h, w=30, d=5, x=7, y=-hole_d))
    outer = s3d.at(outer, rz=-mid)
    opening = s3d.loft("opening", s3d.station(z=-low, w=30, d=36), s3d.station(z=low, w=30, d=36), s3d.station(z=mid, w=hole_w, d=hole_d), s3d.station(z=shoulder, w=25, d=35, y=hy+low), s3d.station(z=crown, w=42, d=60, x=-hx, y=mid+hy), s3d.station(z=h+low, w=w, d=d, x=-hx, y=mid))
    opening = s3d.at(opening, x=hx, y=hy, rz=15)
    outer = s3d.cut(outer, opening)
    s3d.material(outer, "rubber", color="#e6e6e6")
    return s3d.group("rounded_ring", outer)
