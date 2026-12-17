# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a13).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a13" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a13, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def head():
    mass = s3d.at(head_mass(), x=0, y=0, z=0)
    return s3d.assembly("head", mass)


def head_mass(mid=36, tip=29, turn=90):
    sections = [(-52.6, 1, 1), (-41, 41, 38), (-30, 59, 56), (-9, 74, 71), (2, 76, 72), (12, 74, 70), (23, 67, 65), (34, 53, 52), (44, 25, 28), (56, 1, 1)]
    forms = []
    for y, w, h in sections:
        center = tip if y == sections[-1][0] else mid
        forms.append(s3d.station(z=-y, w=w, d=h, y=center))
    mass = s3d.loft("rounded_head", *reversed(forms))
    mass = s3d.at(mass, rx=turn)
    s3d.material(mass, "stone" if False else "plastic", color="#888580", roughness=1)
    return s3d.group("head_mass", mass)