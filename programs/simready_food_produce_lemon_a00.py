# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a00).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a00" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a00, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    fruit = s3d.at(fruit_body(), x=1.5, y=0, z=0.2)
    return s3d.assembly("lemon", fruit)


def fruit_body(n=2):
    sections = []
    for y, w, depth, center in [(-40, 1, 1, 26), (-36, 14, 15, 24), (-30, 21, 22, 26), (-21, 38, 38, 26), (-10, 48, 47, 25.5), (2, 52, 50, 25), (20, 44, 42, 25), (29, 23, 26, 24), (33, 9, 7, 22), (36, 1, 1, 22)]:
        sections.append(s3d.station(z=-y, w=w, d=depth, x=-3.5 if y >= 33 else 0, y=center, n=n))
    skin = s3d.loft("rind", *reversed(sections))
    skin = s3d.at(skin, rx=90)
    s3d.material(skin, "plastic", color="#e6bc21")
    return s3d.group("fruit_body", skin)
