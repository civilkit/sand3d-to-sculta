# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_onion_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_onion_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_onion_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    fruit = s3d.at(fruit_body(), x=-1.6, y=-48.327, z=35.32)
    return s3d.assembly("lemon", fruit)


def fruit_body(w=70.46, d=99.26, h=70.03):
    outline = s3d.poly([(0, 0), (2, 0), s3d.spline([(2, 0), (6.5, 6.3), (10, 11.3), (21.5, 21.3), (29, 31.3), (33.5, 42.3), (w / 2, 53.3), (34.5, 62.3), (30, 72.3), (22, 83.3), (11, 93.3), (5, 98.3), (0, d)]), (0, 0)])
    skin = s3d.revolve("rind", outline)
    skin = s3d.at(skin, rx=-90)
    s3d.material(skin, kind="plastic", color="#edcb27", roughness=0.65)
    return s3d.group("fruit_body", skin)
