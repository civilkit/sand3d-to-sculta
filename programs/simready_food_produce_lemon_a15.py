# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a15).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a15" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a15, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    body = s3d.at(fruit_body(), x=0, y=0, z=0.6)
    return s3d.assembly("lemon", body)


def fruit_body(w=76, h=71.75, center_h=35.8):
    data = [(-45, 1, None, 6, 31), (-40, 38, 36, 0, 36), (-30, 60, 56, 1, 36), (0, w, h, 0, 36), (18, 71, 68, 0, 35), (31, 57, 56, 0, 35), (43, 32, 31, 1, 35), (50, 19, None, 2, 35), (56, 13, None, 4, 36), (59, 1, None, 4, 36)]
    sections = [s3d.station(z=y, w=width, d=width if depth is None else depth, x=x, y=center_h-z, n=1.7 if y>=43 else 2) for y, width, depth, x, z in data]
    body = s3d.loft("fruit", *sections)
    body = s3d.at(body, rx=-90, z=center_h)
    s3d.material(body, "plastic", color="#eac52a", roughness=0.65)
    return s3d.group("fruit_body", body)
