# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lime_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lime_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lime_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    placed = s3d.at(stone(), x=-1, y=0, z=0)
    return s3d.assembly("rounded_stone", placed)


def stone(w=69.7, d=79.9, h=71.61, bulge=3, taper=0.14):
    sections = [(0, 3, 3), (5, 36, 40), (9, 46, 52), (14, 54, 61), (24, 65, 71), (36, w, d), (49, 65, 70), (56, 58, 63), (61, 49, 53), (66, 39, 42), (h, 3, 3)]
    body = s3d.loft("stone", *[s3d.station(z=z, w=a, d=b, x=1-z/h-0.7, y=bulge*(b/d)**16-0.3, n=2-0.15*(b/d)**24, taper=taper*(b/d)**24) for z,a,b in sections])
    s3d.material(body, "plastic", color="#e6e6e6", roughness=1)
    return s3d.group("stone", body)
