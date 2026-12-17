# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=5.2, y=31.5, z=0.2)
    return s3d.assembly("knife", grip)


def handle(w=40, d=150, h=17.1, n=3.5):
    rows = [(-74,35,0),(-68,39,0),(-55,28,-4),(-44,21,-8),(-10,27,-6),(30,26,-6),(44,24,-6),(57,34,0),(68,24,-3),(75,0.2,-5)]
    sections = [s3d.station(z=y, w=width, d=h if -44 <= y <= 44 else h*0.85, x=x, n=n) for y,width,x in rows]
    solid = s3d.loft("grip", *sections)
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "plastic", color="#242424")
    edge = s3d.at(blade(), x=0, y=-157.4, z=7.7)
    return s3d.group("handle", solid, edge)


def blade(w=39, d=166, h=1.6):
    outline = s3d.poly([(-19.2, d/2),(-19.2,-15),s3d.spline([(-18,-42),(-15,-66),(-9,-d/2),(3,-56),(13,-20),(19.2,35),(19.2,d/2)])])
    solid = s3d.extrude("blade", outline, h=h)
    s3d.material(solid, "steel", color="#b9bcc0")
    return s3d.group("blade", solid)
