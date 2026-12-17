# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cushion():
    part = s3d.at(cushion_body(), x=-1.4, y=-1.6, z=0.1)
    return s3d.assembly("cushion", part)


def cushion_body(w=115.2, d=146, mid=28.8, n=2.05, slope=0.015, offset=1.6, edge_n=1.7):
    sections = [(-d/2, w, 1), (-58, 110, 7), (-47, 109, 20), (-22, 105, 40), (-8, 102, 48), (13, 105, 54), (32, 108, 50), (42, 110, 39), (57, 112, 20), (66, 114, 4), (d/2, w, 1)]
    body = s3d.loft("stuffed_fabric", *[s3d.station(z=y+offset if abs(y)<d/2 else y, w=width, d=height, y=y*slope, n=edge_n if y>42 else n) for y, width, height in sections])
    body = s3d.at(body, rx=-90, ry=1.5, z=mid)
    s3d.material(body, "fabric", color="#c7bca6")
    return s3d.group("cushion_body", body)
