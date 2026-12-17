# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_o01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_o01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_o01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    main = s3d.at(blade(), x=-13.2, y=87.5, z=2.3)
    return s3d.assembly("knife", main)


def blade(w=63.67, d=189, h=1.8):
    outline = s3d.poly([(-31.8,-87.5), (-0.8,-89.5), (6.2,-93.5), (26.2,-94.5), s3d.spline([(26.2,-94.5),(31.8,57.5),(30.2,91.5),(29.2,94.5)]), s3d.spline([(29.2,94.5),(16.2,83.5),(-1.8,52.5),(-15.8,11.5),(-27.8,-45.5),(-31.8,-87.5)])])
    steel = s3d.extrude("blade", outline, h=h)
    s3d.material(steel, "steel", color="#aeb1b3")
    grip = s3d.at(handle(), x=11.2, y=-161.8, z=-2.3)
    return s3d.group("blade_group", steel, grip)


def handle(w=38, d=134.5, h=6.94, edge=0.8, lip=2):
    outline = s3d.spline([(-7,65.3),(-4,41.3),(-11,4.3),(-12,-33.7),(-19,-49.7),(-9,-63.7),(4,-66.7),(13,-59.7),(16,-37.7),(16,53.3),(18,65.3)], closed=True)
    grip = s3d.extrude("grip", outline, h=h)
    s3d.fillet(grip, r=edge, edges="top bottom")
    rim = s3d.at(s3d.box("heel_lip", w=w-lip*7, d=lip, h=h-edge), x=lip*2.5, y=d/2-lip*2, z=edge)
    s3d.fillet(rim, r=edge, edges="all")
    grip = s3d.join(grip, rim)
    s3d.material(grip, "plastic", color="#292b2a")
    return s3d.group("handle_group", grip)
