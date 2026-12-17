# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pillow():
    cushion_placed = s3d.at(cushion(), x=0.353, y=0.8592, z=0.065)
    return s3d.assembly("pillow", cushion_placed)


def cushion(w=107.7, d=162.5, h=42.09, seam=22, upper=20.09):
    sections = []
    levels = [(0, 2, 3, 2, -11), (5, 63, 71, 1.9, -8), (11, 88, 117, 2.5, -3), (17, 98, 145, 4, 0), (21, 104, 158, 7, 0)]
    for z, width, depth, n, y in levels:
        sections.append(s3d.station(z=z, w=width, d=depth, n=n, y=y))
    sections.append(s3d.station(z=seam, w=w, d=d, n=18))
    for z, width, depth, n, y in reversed(levels):
        sections.append(s3d.station(z=seam+(seam-z)*upper/seam, w=width, d=depth, n=n, y=y))
    body = s3d.loft("padded_fabric", *sections)
    s3d.material(body, "fabric", color="#e5dfd2")
    return s3d.group("cushion_group", body)
