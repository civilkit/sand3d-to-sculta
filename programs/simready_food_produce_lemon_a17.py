# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a17).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a17" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a17, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def skull():
    mass = s3d.at(skull_mass(), x=0, y=0, z=0)
    return s3d.assembly("skull", mass)


def skull_mass(w=76, h=71.75, back=-51, front=56, mid=36.4):
    mass = s3d.loft("bone", s3d.station(z=-front, w=1, d=1, y=-6), s3d.station(z=-51, w=16, d=17, y=-5), s3d.station(z=-43, w=30, d=31, y=-1.4), s3d.station(z=-30, w=60, d=58, y=-1.4), s3d.station(z=-21, w=69, d=66, y=-1.4), s3d.station(z=-1, w=w, d=h), s3d.station(z=18, w=70, d=67, y=-0.4), s3d.station(z=26, w=64, d=61), s3d.station(z=38, w=48, d=45), s3d.station(z=43, w=36, d=33, y=-2.4), s3d.station(z=49, w=14, d=8, y=-5.4), s3d.station(z=-back, w=1, d=1, y=-5.4))
    mass = s3d.at(mass, rx=90, z=mid)
    s3d.material(mass, "ceramic", color="#ddd9cf")
    return s3d.group("skull_mass", mass)
