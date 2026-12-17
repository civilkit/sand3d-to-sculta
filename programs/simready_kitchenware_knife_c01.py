# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=0.5, y=-69, z=0.123)
    return s3d.assembly("knife", grip)


def handle(w=20.48, d=120.34, h=12.13, nose_w=18.8):
    grip = s3d.loft("grip", s3d.station(z=0, w=nose_w, d=h), s3d.station(z=d, w=w, d=h))
    grip = s3d.at(grip, y=d/2, z=h/2, rx=90)
    s3d.material(grip, "plastic", color="#252525")
    steel = s3d.at(blade(), x=0.5, y=118.5, z=h/2-0.5)
    return s3d.group("handle", grip, steel)


def blade(w=18, d=120, h=1):
    outline = s3d.poly([(-w/2, -d/2), (w/2, -d/2), s3d.spline([(w/2,-d/2), (w/2+0.5,-18), (w/2-1,2), (w/2-5,29), (-w/2+1, d/2)]), (-w/2,-d/2)])
    steel = s3d.extrude("blade", outline, h=h)
    s3d.material(steel, "steel", color="#a4a7aa")
    return s3d.group("blade", steel)
