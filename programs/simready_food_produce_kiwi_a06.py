# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_kiwi_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_kiwi_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_kiwi_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(stone_body(), x=-24.69, y=0.25, z=24.3)
    return s3d.assembly("pebble", body)


def stone_body(w=50.94, h=47.76, tilt=6):
    body = s3d.loft("stone", s3d.station(z=0, w=1, d=1, y=1, n=2), s3d.station(z=4.69, w=33, d=28, n=1.9), s3d.station(z=6.69, w=38, d=32, n=1.9), s3d.station(z=12.69, w=45, d=38, n=1.9), s3d.station(z=19.69, w=47, d=39, n=2), s3d.station(z=25.69, w=h, d=39, n=2.1), s3d.station(z=31.69, w=46, d=38, n=2.2), s3d.station(z=37.69, w=43, d=34, n=2.2), s3d.station(z=44.69, w=36, d=26, n=2.2), s3d.station(z=46.69, w=32, d=21, y=-1, n=2.3), s3d.station(z=w, w=1, d=1, x=3, y=-2, n=2))
    body = s3d.at(body, ry=90)
    body = s3d.transform(body, rx=tilt)
    s3d.material(body, "concrete", color="#a0a09a", roughness=1)
    return s3d.group("stone_body", body)
