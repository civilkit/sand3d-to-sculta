# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_supplies_brush_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_supplies_brush_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_supplies_brush_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def spatula():
    shaft = s3d.at(tapered_shaft(), x=18.3, y=17.82, z=0.1)
    return s3d.assembly("spatula", shaft)


def tapered_shaft(w=13, d=313.1, h=10, tip=5.5, base_z=3.9):
    solid = s3d.loft("shaft",
        s3d.station(z=0, w=tip, d=tip),
        s3d.station(z=80, w=7, d=7, y=0.5),
        s3d.station(z=160, w=8.5, d=8.5, y=1),
        s3d.station(z=240, w=10, d=9.5, y=1.5),
        s3d.station(z=269, w=11, d=h, y=1.5),
        s3d.station(z=291, w=w, d=3.5, y=1.2),
        s3d.station(z=d, w=11, d=4, y=2))
    solid = s3d.at(solid, rx=90, y=d/2, z=base_z)
    s3d.material(solid, "birch", color="#c2a77f")
    return s3d.group("tapered_shaft", solid)
