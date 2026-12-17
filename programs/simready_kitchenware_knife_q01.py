# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_q01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_q01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_q01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=1, y=54)
    return s3d.assembly("knife", grip)


def handle(h=16.06, edge_r=3):
    outline = s3d.spline([(-16,-54), (-10,-62), (2,-61), (12,-41), (9,1), (17,40), (17,47), (11,58), (2,62), (-10,54), (-15,41)], closed=True)
    grip = s3d.extrude("grip", outline, h=h)
    grip = s3d.fillet(grip, r=edge_r, edges="top bottom")
    s3d.material(grip, "plastic", color="#25272a")
    steel = s3d.at(blade(), x=2.616, y=-168, z=(h-2)/2)
    return s3d.group("handle", grip, steel)


def blade(h=2):
    outline = s3d.poly([(-4.6,-109.8), s3d.spline([(-4.6,-109.8), (1.4,-99), (10.4,-58), (16.4,8), (19.4,60), (19.4,95)]), (5.4,99), s3d.spline([(5.4,99), (3.4,105), (5.4,111), (-19.6,111), (-18.6,40), (-16.6,-55), (-14.6,-78), (-8.6,-99), (-4.6,-109.8)])])
    steel = s3d.extrude("steel", outline, h=h)
    s3d.material(steel, "brushed_steel", color="#aeb3b8")
    return s3d.group("blade", steel)
