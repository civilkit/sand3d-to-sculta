# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_tangerine_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_tangerine_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_tangerine_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def orange():
    body = s3d.at(fruit_body(), x=0.5, y=-0.9)
    return s3d.assembly("orange", body)


def fruit_body(w=61.2, d=57.8, h=53, crown_w=17, crown_z=50, hollow=2, nub_d=2.5):
    sections = []
    for z, width in [(0, 23), (1, 32), (3, 41), (6, 48), (9, 53), (13, 57), (22, w), (32, 58), (36, 53), (40, 48), (44, 41), (47, 32), (crown_z, crown_w), (h-hollow, nub_d)]:
        sections.append(s3d.station(z=z, w=width, d=width*d/w, y=(z/h)**3, n=2 if z<22 else 1.8))
    body = s3d.loft("peel", *sections)
    bowl = s3d.at(s3d.sphere("crown_hollow", d=crown_w/2), z=crown_z-hollow)
    body = s3d.cut(body, bowl)
    nub = s3d.at(s3d.cone("nub", d=nub_d, h=h-crown_z+hollow, d2=nub_d/2), z=crown_z-hollow)
    body = s3d.join(body, nub)
    s3d.material(body, "plastic", color="#ec8b16", roughness=0.8)
    return s3d.group("fruit_body", body)
