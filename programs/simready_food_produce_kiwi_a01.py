# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_kiwi_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_kiwi_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_kiwi_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def cap():
    part = s3d.at(rounded_cap(), x=0.6373, y=-4.735, z=0.555)
    return s3d.assembly("cap", part)


def rounded_cap(w=55.41, d=35.04, h=55.41, sides=16):
    # Measured axial distance from the front and ring diameter in millimetres.
    axial_rings = [(0, w), (12.79, w), (19.79, 51.2), (27.79, 39.2), (32.79, 21.2), (d, 0.02)]
    sections = [s3d.at(s3d.polygon(n=sides, d=diameter), z=depth) for depth, diameter in axial_rings]
    bands = [s3d.loft("facet_band", lower, upper) for lower, upper in zip(sections[:-1], sections[1:])]
    solid = s3d.join(bands[0], *bands[1:])
    solid = s3d.at(solid, y=d / 2, z=h / 2, rx=90)
    s3d.material(solid, kind="plastic", color="#e6e6e6", roughness=0.65)
    return s3d.group("rounded_cap", solid)
