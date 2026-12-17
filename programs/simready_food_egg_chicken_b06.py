# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_egg_chicken_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_egg_chicken_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_egg_chicken_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def egg():
    body = s3d.at(egg_body(), x=0, y=0, z=0)
    return s3d.assembly("egg", body)


def egg_body(w=59.56, d=80, h=59.56):
    outline = s3d.poly([(0, 0), s3d.spline([(0, 0), (9, 3), (21, 15), (27, 29), (w / 2, 47), (28, 55), (22, 68), (12, 77), (6, 79), (0, d)]), (0, 0)])
    solid = s3d.revolve("smooth_egg", outline)
    solid = s3d.at(solid, rx=-90, y=-d / 2, z=h / 2)
    s3d.material(solid, kind="plastic", color="#d8bc81", roughness=0.6)
    return s3d.group("egg_body", solid)
