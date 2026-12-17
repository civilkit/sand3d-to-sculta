# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    egg = s3d.at(egg_mass(), z=26)
    foot = s3d.at(crescent_foot(), z=0)
    return s3d.assembly("rounded_stone", egg, foot)


def egg_mass(w=59, d=78, h=50.3, n=2, unit=1):
    body = s3d.loft("egg", egg_section(z=0, w=50, d=75, x=-5, y=-unit, bulge=0.48), egg_section(z=14, w=w, d=d, x=-3, y=unit, bulge=0.48), egg_section(z=26, w=56, d=75, x=-n, y=n), egg_section(z=38, w=46, d=59, x=unit, y=3), egg_section(z=43, w=36, d=46, x=unit, y=3), egg_section(z=48, w=22, d=30, x=n, y=n), egg_section(z=h, w=unit, d=unit, x=n, y=n))
    s3d.material(body, "ceramic", color="#e6e6e6")
    return s3d.group("egg_mass", body)


def egg_section(z, w, d, x, y, bulge=0.43):
    profile = s3d.spline([(-w*0.1, -d*0.49), (w*0.35, -d*0.3), (w*0.48, -d*0.1), (w*bulge, d*0.3), (w*0.15, d*0.49), (-w*0.3, d*0.4), (-w*0.48, d*0.16), (-w*0.4, -d*0.3)], closed=True)
    return s3d.at(profile, x=x, y=y, z=z)


def crescent_foot(w=53, d=76, h=29, n=2, unit=1, turn=9):
    foot = s3d.loft("foot", s3d.station(z=0, w=3, d=5, x=8, y=unit, n=n), s3d.station(z=2, w=25, d=40, x=5, y=unit, n=1.2), s3d.station(z=6, w=36, d=56, x=3, y=-unit, n=1.9), s3d.station(z=10, w=43, d=65, x=unit, y=-unit, n=2.2), s3d.station(z=16, w=49, d=72, x=-unit, y=-unit, n=2.2), s3d.station(z=23, w=w, d=d, x=-2, y=-unit, n=2.2), s3d.station(z=h, w=46, d=70, x=-5, y=-unit, n=n))
    foot = s3d.transform(foot, rz=turn)
    s3d.material(foot, "ceramic", color="#e6e6e6")
    return s3d.group("crescent_foot", foot)
