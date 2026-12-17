# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_m01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_m01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_m01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cushion():
    body = s3d.at(cushion_body(), x=-0.7, y=4.4, z=0.2)
    return s3d.assembly("cushion", body)


def cushion_body(w=115, d=179.6, h=45.7, n=2.4, tilt=-2):
    sections = [(-d/2, w, 1, n), (-82.4, 110, 3, 1.4), (-75.4, 108, 16, 2), (-56.4, 97, 37, 2.5), (-32.4, 90, h, 2.7), (-2.4, 87, 43, n), (27.6, 94, 30, n), (49.6, 101, 19, 2.3), (78.6, 112, 4, 1.2), (85.6, 114, 1.5, n), (d/2, w, 1, n)]
    puff = s3d.loft("puff", *[s3d.station(z=y, w=width, d=thick, y=-h/2, n=square) for y, width, thick, square in sections])
    puff = s3d.at(puff, rx=-90, ry=tilt, x=-h*tilt/180)
    s3d.material(puff, "fabric", color="#e6e6e6")
    return s3d.group("cushion_body", puff)
