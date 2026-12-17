# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_freshCarrot_a07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_freshCarrot_a07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_freshCarrot_a07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tapered_root():
    placed = s3d.at(root_body(), z=11.1)
    return s3d.assembly("tapered_root", placed)


def root_body(base=11.1, turn=90):
    sections = []
    for y, w, h, bottom in [(84.7, 1, 2, 25), (81, 18, 19, 16), (68, 26, 28, 12), (55, 27, 28, 12), (40, 25, 25, 12), (0, 22, 20, 12), (-40, 21, 19, 12), (-70, 12, 14, 13), (-81, 8, 9, 14), (-85.1, 1, 2, 18)]:
        sections.append(s3d.station(z=-y, w=w, d=h, x=y*y / 2500 - (1.5 if y >= 0 else 0), y=bottom + h / 2 - base))
    solid = s3d.at(s3d.loft("root", *sections), rx=turn)
    s3d.material(solid, "plastic", color="#ba782e", roughness=0.8)
    return s3d.group("root_body", solid)
