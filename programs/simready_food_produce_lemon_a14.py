# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a14).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a14" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a14, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    body = s3d.at(fruit_body(), x=0, y=0, z=0.55)
    return s3d.assembly("lemon", body)


def fruit_body(w=76.06, h=71.75, center_h=35.88):
    sections = [s3d.station(z=-45.75, w=1, d=1),
                s3d.station(z=-42, w=27, d=30),
                s3d.station(z=-38, w=45, d=43),
                s3d.station(z=-25, w=65, d=62),
                s3d.station(z=0, w=w, d=h),
                s3d.station(z=25, w=65, d=63),
                s3d.station(z=37, w=47, d=46),
                s3d.station(z=43, w=33, d=32),
                s3d.station(z=52, w=18, d=18),
                s3d.station(z=58.75, w=1, d=1)]
    body = s3d.at(s3d.loft("lemon_skin", *sections), rx=-90, z=center_h)
    s3d.material(body, kind="plastic", color="#eac329", roughness=0.65)
    return s3d.group("fruit_body", body)
