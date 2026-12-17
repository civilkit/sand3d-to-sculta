# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_egg_chicken_b12).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_egg_chicken_b12" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_egg_chicken_b12, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def egg():
    body = s3d.at(egg_body(), x=0, y=0, z=0)
    return s3d.assembly("egg", body)


def egg_body(w=59.56, d=80, h=59.57):
    profile = s3d.poly([(0, -d / 2), s3d.spline([(0, -d / 2), (9, -37), (20, -26), (26, -14), (28.5, -6), (w / 2, 5), (27.5, 17), (22, 28), (11, 37), (0, d / 2)]), (0, -d / 2)])
    solid = s3d.revolve("egg_shell", profile)
    solid = s3d.at(solid, rx=90, z=h / 2)
    solid = s3d.transform(solid, mirror="y")
    s3d.material(solid, kind="ceramic", color="#e9ddc5")
    return s3d.group("egg_body", solid)
