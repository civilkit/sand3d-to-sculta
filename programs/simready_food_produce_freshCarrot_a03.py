# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_freshCarrot_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_freshCarrot_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_freshCarrot_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carrot():
    body = s3d.at(tapered_body(), x=2.949, y=-68.53, z=5.45)
    return s3d.assembly("carrot", body)


def tapered_body(w=39.14, d=161.7, h=40.14):
    sections = []
    for pos, width in [(0, 0.3), (2, 11), (6, 27), (15, 37), (30, w), (60, 36), (95, 32), (125, 26), (145, 19), (157, 10), (d, 0.3)]:
        sections.append(s3d.station(z=pos, w=width, d=width*h/w))
    skin = s3d.loft("body", *sections)
    skin = s3d.at(skin, rx=-90, z=h/2)
    s3d.material(skin, "plastic", color="#d77928", roughness=0.8)
    return s3d.group("tapered_body", skin)
