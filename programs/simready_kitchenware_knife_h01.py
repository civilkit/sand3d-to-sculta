# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    handle_placed = s3d.at(handle(), x=0, y=-29, z=0.21)
    blade_placed = s3d.at(blade(), x=0, y=63.5, z=1.95)
    return s3d.assembly("knife", handle_placed, blade_placed)


def handle(h=4.119, edge=0.65, back=7.7, front=42, butt=-40.5):
    outline = s3d.poly([(back,front), (-6.8,front), s3d.spline([(-7.5,38),(-6,31),(-4,24),(-4.8,10),(-5.8,0),(-5,-16),(-4,-23),(-7,-34),(-5,-38),(0,butt),(5,-39),(back,-34)]), (back,front)])
    solid = s3d.extrude("grip", outline, h=h)
    solid = s3d.fillet(solid, r=edge, edges="top bottom")
    s3d.material(solid, "plastic", color="#292b2d")
    return s3d.group("handle_group", solid)


def blade(h=0.7, back=6.8, root=-53, tip=54.14, edge=-6.6):
    outline = s3d.poly([(back,root),(back,tip),s3d.spline([(2,41),(-2,29),(-5,16),(edge,0),(edge,-30),(edge,root)]),(back,root)])
    solid = s3d.extrude("steel_blade", outline, h=h)
    solid = s3d.chamfer(solid, d=h/3, edges="top bottom")
    s3d.material(solid, "steel", color="#b9bdc2")
    return s3d.group("blade_group", solid)
