# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_y01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_y01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_y01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    base = s3d.at(tang(), x=0, y=0, z=9.2)
    handle = s3d.at(grip(), x=0, y=0, z=0.35)
    edge = s3d.at(blade(), x=0, y=0, z=10.25)
    return s3d.assembly("knife", base, handle, edge)


def tang(h=2.6):
    outline = s3d.poly([(-18,-63), s3d.spline([(-13,-74),(-2,-83),(3,-82),(7,-69),(12,-36),(12,18)]), (12,27),(-11,27),(-17,24),(-16,20),(-8,15), s3d.spline([(-6,10),(-6,-8),(-9,-27),(-18,-63)])])
    strip = s3d.extrude("exposed_tang", outline, h=h)
    s3d.material(strip, "steel", color="#92989c")
    return s3d.group("tang", strip)


def grip(h=20, n=1.5):
    core = s3d.loft("rounded_grip",
        s3d.station(z=-80, w=6, d=3, x=-1, n=n),
        s3d.station(z=-73, w=18, d=14, x=-3, n=n),
        s3d.station(z=-60, w=26, d=h, x=-4, n=n),
        s3d.station(z=-35, w=22, d=h-1, x=1, n=n),
        s3d.station(z=-12, w=18, d=h-2, x=3, n=n),
        s3d.station(z=12, w=18, d=h-3, x=3, n=n),
        s3d.station(z=20, w=19, d=12, x=2, n=n))
    core = s3d.at(core, rx=-90, z=h/2)
    s3d.material(core, "walnut", color="#50382a", roughness=0.4)
    return s3d.group("grip", core)


def blade(h=0.8):
    profile = s3d.poly([(-11,25),(12,25),(12,53),(13,74),(1,144),s3d.spline([(-6,134),(-11,113),(-11,85),(-11,25)])])
    steel = s3d.extrude("blade", profile, h=h)
    s3d.material(steel, "steel", color="#a6adb2", roughness=0.28)
    return s3d.group("blade", steel)
