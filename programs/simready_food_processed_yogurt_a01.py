# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_yogurt_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_yogurt_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_yogurt_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cap():
    body_placed = s3d.at(body(), z=0)
    top_placed = s3d.at(top(), z=43)
    return s3d.assembly("cap", body_placed, top_placed)


def body(w=43, h=44, n=6.1, base_w=26):
    solid = s3d.loft("body", s3d.station(z=0, w=base_w, d=base_w, n=8), s3d.station(z=1, w=32, d=32, n=7.1), s3d.station(z=2, w=38, d=38, n=6.2), s3d.station(z=5, w=41, d=41, n=6.3), s3d.station(z=13, w=w, d=w, n=n), s3d.station(z=40, w=w, d=w, n=n), s3d.station(z=h, w=44, d=44, n=n))
    s3d.material(solid, "plastic", color="#858585", roughness=0.4)
    return s3d.group("body_group", solid)


def top(w=63, h=8, n=6.1, neck=44):
    solid = s3d.loft("top", s3d.station(z=0, w=neck, d=neck, n=n), s3d.station(z=3, w=48, d=48, n=n), s3d.station(z=5, w=52, d=52, n=n), s3d.station(z=6, w=57, d=57, n=n), s3d.station(z=7, w=62, d=62, n=n), s3d.station(z=h, w=w, d=w, n=n))
    s3d.material(solid, "plastic", color="#858585", roughness=0.4)
    return s3d.group("top_group", solid)