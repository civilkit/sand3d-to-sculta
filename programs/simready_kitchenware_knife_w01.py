# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_w01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_w01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_w01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=-1, y=-35, z=0.1)
    return s3d.assembly("knife", grip)


def handle(h=9.1, rounding=4):
    outline = s3d.spline([(20,61),(18,-15),(10,-61),(6,-64),(-14,-57),(-20,-52),(-12,-26),(-11,8),(-7,41),(-19,61),(-13,64)], closed=True)
    grip = s3d.extrude("grip", outline, h=h)
    grip = s3d.fillet(grip, r=rounding, edges="top bottom")
    s3d.material(grip, "rubber", color="#26282a")
    steel = s3d.at(blade(), x=1, y=129.4, z=3.7)
    return s3d.group("handle", grip, steel)


def blade(h=1.7):
    outline = s3d.poly([(-16.5,-70.25),(19,-70.25),(14,4), (3,70.25),s3d.spline([(3,70.25),(-8,54),(-14,35),(-16,10),(-16,-30),(-15,-57),(-16.5,-70.25)])])
    steel = s3d.extrude("blade", outline, h=h)
    s3d.material(steel, "steel", color="#adb0b3")
    return s3d.group("blade", steel)
