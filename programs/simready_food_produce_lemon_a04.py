# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    body = s3d.at(fruit_body(), z=0.135)
    return s3d.assembly("lemon", body)


def fruit_body(half_length=38.805, radius=26.865):
    outline = s3d.poly([s3d.spline([(0, -half_length), (3.5, -38), (8, -34), (15, -30), (22, -22), (25, -14), (radius, -2), (26, 10), (23.3, 18), (17.5, 26), (11.5, 30), (6.5, 34), (2.5, 38), (0, half_length)])])
    skin = s3d.revolve("skin", outline)
    skin = s3d.at(skin, ry=90, z=radius)
    s3d.material(skin, kind="plastic", color="#e8c52b", roughness=0.6)
    return s3d.group("fruit_body", skin)