# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_sweetPotato_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_sweetPotato_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_sweetPotato_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def potato():
    placed = s3d.at(tuber(), x=0, y=0, z=0)
    return s3d.assembly("potato", placed)


def tuber(n=1.95, tip=0.6, tilt=-45):
    def section(x, w, d, z, y):
        a = math.radians(tilt)
        return s3d.station(z=x, w=w, d=d, x=-(z*math.cos(a)-y*math.sin(a)), y=y*math.cos(a)+z*math.sin(a), n=n)
    body = s3d.loft("skin",
        section(-59.9, tip, tip, 22, -1),
        section(-55, 16, 18, 24, -3),
        section(-46, 28, 26, 26, -1),
        section(-23, 48, 43, 24, 0),
        section(2, 54, 48, 25.5, 2),
        section(30, 44, 40, 24, 0),
        section(47, 29, 25, 19, -1),
        section(55, 13, 14, 16, -3),
        section(60.2, tip, tip, 16, -3))
    body = s3d.at(body, ry=90)
    body = s3d.transform(body, rx=tilt)
    s3d.material(body, "plastic", color="#947448", roughness=1)
    return s3d.group("tuber", body)
