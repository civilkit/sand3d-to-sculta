# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_o01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_o01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_o01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(crescent_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def crescent_body(mid=17, turn=90, exponent=2.1, tip=0.5, slope=8):
    sections = [(-85, 67, 3, 4), (-78, 58, 31, 13), (-69, 29, 52, 14), (-50, 3, 45, 30), (-20, -11, 41, 34), (20, -13, 40, 34), (55, 3, 46, 32), (78, 21, 43, 26), (91, 39, tip, tip)]
    shape = s3d.loft("fruit", *[s3d.station(z=x, w=h, d=d, x=-(mid + min(0, (x+50)/slope) + max(0, (x-75)/slope)), y=y, n=exponent) for x, y, d, h in sections])
    shape = s3d.at(shape, ry=turn)
    s3d.material(shape, "plastic", color="#e6c536")
    return s3d.group("crescent_body", shape)
