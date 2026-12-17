# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    fruit = s3d.at(fruit_body(), x=0.3, y=0.8, z=0.6)
    return s3d.assembly("lemon", fruit)


def fruit_body(w=75.9, h=71.7, back=-51.6, tip=51.6):
    body = s3d.loft("skin",
        s3d.station(z=back, w=1, d=1, x=5, y=5),
        s3d.station(z=-41, w=38, d=36, x=1, y=1),
        s3d.station(z=-29, w=61, d=58, x=1),
        s3d.station(z=-20, w=69, d=66),
        s3d.station(z=-1, w=w, d=h),
        s3d.station(z=17, w=71, d=68),
        s3d.station(z=30, w=60, d=58, y=1),
        s3d.station(z=41, w=34, d=34, n=1.8),
        s3d.station(z=48, w=17, d=17, x=2, y=4),
        s3d.station(z=tip, w=1, d=1, x=2, y=4))
    body = s3d.at(body, rx=-90, z=h/2)
    s3d.material(body, "plastic", color="#e8c523", roughness=0.65)
    return s3d.group("fruit_body", body)
