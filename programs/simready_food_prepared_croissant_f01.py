# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_croissant_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_croissant_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_croissant_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def croissant():
    body = s3d.at(wrapped_body(), x=0, y=0, z=0)
    return s3d.assembly("croissant", body)


def wrapped_body(tip_center=16, floor=0.5):
    sizes = [(-83, 1, 1, 0), (-75, 24, 21, 2), (-59, 32, 29, -1), (-44, 41, 36, 3), (-28, 49, 40, 2), (-13, 53, 45, 4), (3, 68, 47, 5), (25, 49, 42, -1), (38, 46, 39, 0), (50, 39, 36, -2), (64, 29, 28, 2), (80, 15, 18, 4), (87.1, 1, 1, 0)]
    sections = []
    for x, breadth, height, bend in sizes:
        center = max(height / 2 + floor, tip_center)
        sections.append(s3d.station(z=x - sizes[0][0], w=height, d=breadth, x=-center, y=bend, n=2))
    dough = s3d.loft("dough", *sections)
    dough = s3d.at(dough, ry=90, x=sizes[0][0])
    s3d.material(dough, "plastic", color="#bd7939")
    return s3d.group("wrapped_body", dough)
