# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_m01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_m01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_m01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=-2.5, y=-39.5, z=0.265)
    steel = s3d.at(blade(), x=-5.987, y=70.5, z=3.8)
    return s3d.assembly("knife", grip, steel)


def handle(w=19, d=93, h=8.426):
    body = s3d.loft("grip", s3d.station(z=-d/2, w=1, d=h/3, x=0.5, n=2.4), s3d.station(z=-43, w=9, d=h*0.85, x=0.5, n=2.4), s3d.station(z=-33, w=18, d=h, x=-1.5, n=2.4), s3d.station(z=-30, w=w, d=h, x=-1.5, n=2.4), s3d.station(z=-24, w=14, d=h, x=1, n=2.4), s3d.station(z=0, w=14, d=h, x=1.5, n=2.4), s3d.station(z=30, w=13, d=h, x=2.5, n=2.4), s3d.station(z=d/2, w=14, d=h*0.8, x=1.5, n=2.4))
    body = s3d.at(body, rx=-90, z=h/2)
    s3d.material(body, "plastic", color="#252525", roughness=0.32)
    return s3d.group("handle", body)


def blade(w=30.73, d=137.44, h=1):
    outline = s3d.poly([(12,-d/2), (w/2,d/2), s3d.spline([(w/2,d/2),(7,62),(-5,43),(-11,15),(-w/2,-32),(-w/2,-60)]), (0,-d/2)])
    steel = s3d.extrude("blade", outline, h=h)
    s3d.chamfer(steel, d=h*0.4, edges="top bottom")
    s3d.material(steel, "steel", color="#b7b9bc", roughness=0.28)
    return s3d.group("blade", steel)
