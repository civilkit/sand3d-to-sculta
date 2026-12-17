# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    mass = s3d.at(egg_mass(), x=0, y=0, z=0)
    return s3d.assembly("rounded_stone", mass)


def egg_mass(h=72, w=76, tip=56):
    mass = s3d.loft("stone", s3d.station(z=-tip, w=1, d=1, y=-7), s3d.station(z=-51, w=16, d=17, y=-5, x=3), s3d.station(z=-43, w=32, d=31, y=-1, x=1), s3d.station(z=-36, w=48, d=47, y=-1, x=1), s3d.station(z=-21, w=69, d=66, y=-1), s3d.station(z=-1, w=w, d=h), s3d.station(z=18, w=70, d=67), s3d.station(z=32, w=57, d=54, x=1), s3d.station(z=43, w=36, d=33, y=-2, x=2), s3d.station(z=49, w=14, d=8, y=-5, x=6), s3d.station(z=52, w=1, d=1, y=-5, x=6))
    mass = s3d.at(mass, rx=90, z=h/2)
    s3d.material(mass, "concrete", color="#a5a19a")
    return s3d.group("egg_mass", mass)
