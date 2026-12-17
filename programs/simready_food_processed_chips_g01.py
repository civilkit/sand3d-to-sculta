# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cushion():
    part = s3d.at(cushion_body(), x=-1.249, y=0.944, z=0.27)
    return s3d.assembly("cushion", part)


def cushion_body(w=110.2, d=155.6, h=38.92, seam=19.7, tilt=-1.5):
    ys = [-d/2, -71, -55, -25, 1, 22, 40, 66, d/2]
    heights = [1, 4, 24, h, 36, 26, 17, 5, 1]
    widths = [w, 107, 103, 103, 101, 104, 104, 104, w]
    powers = [2, 2.8, 3, 2.2, 2.2, 2.5, 3, 2.8, 2]
    centers = [0, 1, 1, 2, 1, 0, -1, -1, 0]
    sections = [s3d.station(z=-y, w=width, d=height, x=center, y=seam, n=power) for y, width, height, power, center in zip(ys, widths, heights, powers, centers)]
    body = s3d.loft("filled_cushion", *reversed(sections))
    body = s3d.transform(body, rx=90)
    body = s3d.transform(body, ry=tilt)
    s3d.material(body, "fabric", color="#e6e6e6")
    return s3d.group("cushion_body", body)
