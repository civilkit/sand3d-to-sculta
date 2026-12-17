# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(curved_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def curved_body(h=34.37, tip=0.5):
    sections = [(-86.43, 49, 4, tip), (-82, 45, 18, 8), (-75, 22, 30, 11), (-68, 12, 32, 24), (-48, 0, 37, 33), (-2, -12, 34, h), (42, -4, 34, 32), (70, 6, 28, 25), (85, 13, 19, 16), (93.57, 17, tip, tip)]
    skin = s3d.loft("banana_skin", *[s3d.station(z=x, w=thick, d=width, y=y) for x, y, width, thick in sections])
    skin = s3d.at(skin, ry=90, z=h / 2)
    s3d.material(skin, "plastic", color="#edcd38", roughness=0.48)
    return s3d.group("curved_body", skin)
