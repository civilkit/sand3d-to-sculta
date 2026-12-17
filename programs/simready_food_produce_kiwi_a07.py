# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_kiwi_a07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_kiwi_a07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_kiwi_a07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    mass = s3d.at(rounded_mass(), x=0, y=0, z=0.42)
    return s3d.assembly("pebble", mass)


def rounded_mass(length=50.94, n=2.1, tilt=6):
    body = s3d.loft("stone",
        s3d.station(z=0, w=1, d=1, n=n),
        s3d.station(z=3.7, w=25, d=29, n=1.9),
        s3d.station(z=5.7, w=30, d=35, n=1.9),
        s3d.station(z=15.7, w=38, d=46, n=2),
        s3d.station(z=20.7, w=39.6, d=48, n=2),
        s3d.station(z=25.7, w=39.6, d=48, n=n),
        s3d.station(z=30.7, w=38.4, d=47, n=n),
        s3d.station(z=35.7, w=36, d=45, n=2.2),
        s3d.station(z=40.7, w=32, d=41, n=n),
        s3d.station(z=45.7, w=23, d=34, n=2.2),
        s3d.station(z=length, w=1, d=1, x=-1.5, y=-3, n=n))
    body = s3d.at(body, rx=90, rz=90, x=-24.6885)
    body = s3d.transform(body, rx=tilt, z=23.88)
    s3d.material(body, "concrete", color="#e6e6e6")
    return s3d.group("rounded_mass", body)
