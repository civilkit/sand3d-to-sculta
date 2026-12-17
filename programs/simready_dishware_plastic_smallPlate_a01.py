# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-dishware_plastic_smallPlate_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "dishware_plastic_smallPlate_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/dishware_plastic_smallPlate_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    body = s3d.at(bowl_body(), z=0.25)
    return s3d.assembly("bowl", body)


def bowl_body(w=99.22, h=45.48, n=3.5, floor=5, rim=1.5):
    outer = s3d.loft("outside",
        s3d.station(z=0, w=48, d=48, n=n),
        s3d.station(z=2, w=60, d=60, n=n),
        s3d.station(z=5, w=73, d=73, n=n),
        s3d.station(z=11, w=85, d=85, n=n),
        s3d.station(z=20, w=92, d=92, n=n),
        s3d.station(z=35, w=98, d=98, n=n),
        s3d.station(z=h, w=w, d=w, n=n))
    inner = s3d.loft("hollow",
        s3d.station(z=floor, w=36, d=36, n=n),
        s3d.station(z=6, w=55, d=55, n=n),
        s3d.station(z=10, w=75, d=75, n=n),
        s3d.station(z=18, w=87, d=87, n=n),
        s3d.station(z=28, w=92, d=92, n=n),
        s3d.station(z=h+rim, w=w-2*rim, d=w-2*rim, n=n))
    body = s3d.cut(outer, inner)
    s3d.material(body, "ceramic", color="#c4c2bd")
    return s3d.group("bowl_body", body)