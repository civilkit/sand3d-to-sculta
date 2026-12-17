# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a11).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a11" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a11, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    body = s3d.at(stone_body(), x=0, y=0, z=0)
    return s3d.assembly("rounded_stone", body)


def stone_body(w=76, h=72, d=108.6):
    profiles = [(-52,6,5,32), (-38,47,44,36), (-25,65,62,36), (-12,73,70,37), (2,w,h,36), (15,73,69,36), (28,62,60,35), (42,36,34,35), (d-53,1,1,29)]
    mass = s3d.loft("rounded_mass", *[s3d.station(z=y, w=width, d=height, y=-center) for y,width,height,center in profiles])
    mass = s3d.at(mass, rx=-90)
    s3d.material(mass, "stone" if False else "concrete", color="#888580")
    return s3d.group("stone_body", mass)
