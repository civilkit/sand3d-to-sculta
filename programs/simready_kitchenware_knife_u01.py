# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_u01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_u01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_u01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    main = s3d.at(blade(), x=3.7, y=130.8, z=3.1)
    return s3d.assembly("knife", main)


def blade(w=40.8, d=206, h=2, heel=9):
    outline = s3d.poly([(-16.7,-d/2),(-16.7,47),s3d.spline([(-16.7,47),(-13,81),(-8,98),(-5, d/2),(2,88),(10,55),(16,12),(20,-55),(w/2,-94)]),(heel-w/2,-98),(heel-w/2,-d/2)])
    steel = s3d.extrude("steel_blade", outline, h=h)
    s3d.material(steel, "brushed_steel", color="#b9bec2")
    grip = s3d.at(handle(), x=-2.2, y=-166.3, z=-2.9)
    return s3d.group("blade", steel, grip)


def handle(w=38, d=126, h=7.451, rounding=2):
    outline = s3d.spline([(-14.5,d/2),(-17.5,25),(-17.5,-22),(-14.5,-45),(-7,-59),(0,-d/2),(9,-60),(17.5,-52),(18.5,-43),(12,-24),(13,18),(8,d/2)], closed=True)
    grip = s3d.extrude("grip", outline, h=h)
    s3d.fillet(grip, r=rounding, edges="top bottom")
    s3d.material(grip, "plastic", color="#242424", roughness=0.45)
    return s3d.group("handle", grip)
