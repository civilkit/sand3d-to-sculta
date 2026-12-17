# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_freshCarrot_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_freshCarrot_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_freshCarrot_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tapered_form():
    body = s3d.at(bowed_body(), x=0, y=0, z=0)
    return s3d.assembly("tapered_form", body)


def bowed_body(length=175.1):
    sections = []
    for along, w, h in [(-length/2, 1, 1), (-82, 9, 8), (-70, 15, 13), (-55, 18, 16), (-39, 21, 20), (-8, 21, 21), (23, 25, 23), (39, 26, 24), (55, 28, 27), (70, 27, 27), (79, 24, 24), (85, 15, 15), (length/2, 1, 1)]:
        cx = 3 * max(0, 1 - abs(along + 8) / 80)
        cz = 11.5 + along / 28
        sections.append(s3d.station(z=along, w=w, d=h, x=cx, y=-cz))
    solid = s3d.loft("body", *sections)
    solid = s3d.at(solid, rx=-90)
    s3d.material(solid, "birch", color="#b89969")
    return s3d.group("bowed_body", solid)