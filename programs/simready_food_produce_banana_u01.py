# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_u01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_u01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_u01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(curved_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def curved_body(center_h=16.7, turn=90, droop_span=50):
    samples = [(-88, 2, 3, 13), (-83, 15, 30, 13), (-72, 26, 46, 9), (-51, 31, 44, -6), (-3, 33, 40, -17), (38, 30, 42, -6), (62, 28, 44, 11), (76, 18, 35, 22), (82, 2, 3, 37)]
    sections = [s3d.station(z=p, w=h, d=d, x=-center_h+(p/droop_span)**2, y=y) for p, h, d, y in samples]
    flesh = s3d.loft("peel", *sections)
    flesh = s3d.at(flesh, ry=turn)
    s3d.material(flesh, "plastic", color="#e4c440")
    stem = s3d.at(stalk(), x=-83, y=30, z=14)
    return s3d.group("curved_body", flesh, stem)


def stalk(length=35, width=7, thick=6):
    stem = s3d.loft("stem", s3d.station(z=0, w=width, d=thick), s3d.station(z=length/3, w=width/2, d=thick/2, x=0), s3d.station(z=length*0.8, w=width, d=thick, x=-width/2), s3d.station(z=length, w=width/3, d=thick/3, x=-width))
    stem = s3d.at(stem, rx=-90)
    s3d.material(stem, "plastic", color="#948044")
    return s3d.group("stalk", stem)
