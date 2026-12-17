# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_p01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_p01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_p01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def fruit_body(mid=15):
    body = s3d.loft("skin",
        fruit_section(-85, 28, 10, 7),
        fruit_section(-82, 16, 38, 12),
        fruit_section(-79, 11, 38, 18),
        fruit_section(-63, -2, 40, 27),
        fruit_section(-32, -15, 36),
        fruit_section(-9, -18, 37, 30),
        fruit_section(30, -10, 35),
        fruit_section(61, 3, 32, 25),
        fruit_section(72, 11, 26, 16),
        fruit_section(78, 18, 2, 3))
    body = s3d.at(body, ry=90, z=mid)
    s3d.material(body, "plastic", color="#e5c436")
    stem = s3d.at(stalk(), x=-84, y=26, z=14)
    return s3d.group("fruit_body", body, stem)


def fruit_section(x, y, breadth, height=29):
    return s3d.station(z=x, w=height, d=breadth, y=y, x=max(0, x)/40)


def stalk(w=6, h=5, length=20):
    stem = s3d.loft("stem", s3d.station(z=0, w=w, d=h), s3d.station(z=length/2, w=4, d=5, x=-1), s3d.station(z=length, w=5, d=6, x=0))
    stem = s3d.at(stem, rx=-90, rz=16)
    tip = s3d.at(s3d.loft("tip", s3d.station(z=0, w=5, d=6), s3d.station(z=3, w=9, d=7), s3d.station(z=5, w=4, d=3)), rx=-90, rz=16, x=-6, y=17)
    s3d.join(stem, tip)
    s3d.material(stem, "plastic", color="#80723a", roughness=0.8)
    return s3d.group("stalk", stem)
