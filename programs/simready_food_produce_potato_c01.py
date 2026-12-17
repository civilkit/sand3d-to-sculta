# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def pebble():
    part = s3d.at(rounded_mass(), x=0, y=0, z=0)
    return s3d.assembly("pebble", part)


def rounded_mass(w=91.52, h=70.68, tilt=45, ratio=0.88, mid=35):
    sections = [(-44.236, 1, -3), (-42, 25, -3), (-36, 43, -3), (-25, 64, -1), (-10, 74, 0), (2, 75.8, 0), (19, 64.5, -2), (35, 48.5, -5), (40, 39, -5), (45, 23, -5), (47.284, 1, -6)]
    c = math.cos(math.radians(tilt))
    t = math.sin(math.radians(tilt))
    stations = []
    for p, diam, cy in sections:
        cz = mid + (1 if -30 < p < 0 else (-1 if p < -30 or 10 < p < 40 else 0))
        ellipticity = ratio if p < 10 else (0.9 if p < mid else 0.96)
        breadth = diam*0.99 if p<10 else diam
        stations.append(s3d.station(z=p, w=breadth, d=breadth*ellipticity, x=cy*t-(cz-h/2)*c, y=cy*c+(cz-h/2)*t))
    mass = s3d.loft("stone", *stations)
    mass = s3d.at(mass, ry=90)
    mass = s3d.transform(mass, rx=tilt, z=h/2)
    s3d.material(mass, "concrete", color="#99958d")
    return s3d.group("rounded_mass", mass)
