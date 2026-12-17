# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_pear_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_pear_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_pear_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pear():
    body = s3d.at(pear_body(), x=-2, y=0, z=0)
    return s3d.assembly("pear", body)


def pear_body(n=1.9):
    body = s3d.loft("fruit",
        s3d.station(z=-45.2, w=1, d=1, y=33, n=n),
        s3d.station(z=-39, w=32, d=32, y=33, n=n),
        s3d.station(z=-28, w=49, d=51, y=31, n=n),
        s3d.station(z=-15, w=57.5, d=59, y=30, n=n),
        s3d.station(z=-3, w=55, d=58, y=29, n=n),
        s3d.station(z=11, w=40, d=47, x=-1, y=24, n=n),
        s3d.station(z=26, w=30, d=32, x=-0.5, y=16, n=n),
        s3d.station(z=42, w=19, d=20, y=11, n=n),
        s3d.station(z=53, w=3.5, d=4, y=10, n=n))
    body = s3d.at(body, rx=90)
    s3d.material(body, "plastic", color="#b9a642", roughness=0.65)
    stalk = s3d.at(stem(), x=3.7, y=-62.8, z=7.3)
    return s3d.group("pear_body", body, stalk)


def stem(d=2.8, length=21, h=7):
    stalk = s3d.wire("stalk", s3d.spline([(-3, length/2+3, h/2-1), (0, 0, h/2-1), (1, -length/3, h/2), (1, -length/2, h-2)]), d=d)
    tip = s3d.at(s3d.sphere("blunt_tip", d=d*1.3), x=1, y=-length/2, z=h-2-d*0.65)
    stalk = s3d.join(stalk, tip)
    s3d.material(stalk, "walnut", color="#70502d")
    return s3d.group("stem", stalk)
