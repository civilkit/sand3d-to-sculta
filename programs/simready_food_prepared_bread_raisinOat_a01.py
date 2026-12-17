# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bread_raisinOat_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bread_raisinOat_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/19512d4dd4b7c0868530efd3ec62277fa2dc1cde/food_prepared_bread_raisinOat_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_body():
    placed = s3d.at(body(), y=-0.4, z=2)
    return s3d.assembly("rounded_body", placed)


def body(w=240, d=126, h=123.6):
    solid = s3d.loft("body",
        s3d.station(z=0, w=226, d=116, n=16),
        s3d.station(z=7.6, w=232, d=122, n=16),
        s3d.station(z=38.6, w=238, d=124, n=20),
        s3d.station(z=73.6, w=w, d=d, n=14),
        s3d.station(z=96.6, w=238, d=128, n=6, y=-2),
        s3d.station(z=108.6, w=226, d=114, n=4, x=-4, y=-3),
        s3d.station(z=116.6, w=190, d=86, n=2.6, x=-12, y=-3),
        s3d.station(z=h, w=110, d=30, n=2, x=-45, y=-3))
    solid = s3d.at(solid, rz=1)
    s3d.material(solid, "rubber", color="#e6e6e6")
    return s3d.group("body", solid)
