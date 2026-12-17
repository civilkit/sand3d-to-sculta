# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a12).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a12" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a12, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    part = s3d.at(stone_body(), x=0, y=0, z=0.55)
    return s3d.assembly("rounded_stone", part)


def stone_body(center_h=35.5, tilt=90):
    sections = []
    for y, w, h in [(-52.6, 1, 1), (-41, 41, 38), (-30, 59, 56), (-20, 70, 66), (-9, 74, 71), (2, 76, 71.75), (12, 74, 70), (23, 67, 65), (34, 53, 52), (44, 25, 28), (56, 1, 1)]:
        dz = min(0, (44-y)/2) if y > 44 else min(0, (y+30)/6)
        sections.append(s3d.station(z=-y, w=w, d=h, y=dz))
    body = s3d.loft("stone", *sections)
    body = s3d.at(body, rx=tilt, z=center_h)
    s3d.material(body, "stone" if False else "concrete", color="#85817a")
    return s3d.group("stone_body", body)