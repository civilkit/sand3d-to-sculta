# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_brown_b08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_brown_b08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_brown_b08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tiered_block():
    base = s3d.at(bottom_tier(), z=2)
    middle = s3d.at(middle_tier(), z=53)
    whole = s3d.join(base.children[0], *middle.children)
    return s3d.assembly("tiered_block", whole)


def bottom_tier(w=356, d=406, h=51, recess=2):
    solid = s3d.box("bottom", w=w, d=d, h=h)
    solid = s3d.chamfer(solid, d=recess, edges="top")
    neck = s3d.at(s3d.box("shoulder", w=w-recess*2, d=d-recess*2, h=recess), z=h-recess/2)
    solid = s3d.join(solid, neck)
    s3d.material(solid, "plastic", color="#303034")
    return s3d.group("bottom_tier", solid)


def middle_tier(w=356, d=406, h=50, recess=2):
    solid = s3d.box("middle", w=w, d=d, h=h)
    solid = s3d.chamfer(solid, d=recess, edges="top bottom")
    neck = s3d.at(s3d.box("shoulder", w=w-recess*2, d=d-recess*2, h=recess), z=h-recess/2)
    solid = s3d.join(solid, neck)
    s3d.material(solid, "plastic", color="#303034")
    top = s3d.at(top_tier(), z=h)
    solid = s3d.join(solid, *top.children)
    return s3d.group("middle_tier", solid)


def top_tier(w=356, d=406, h=51, bevel=2, groove_w=2, groove_depth=2):
    solid = s3d.box("top", w=w, d=d, h=h)
    solid = s3d.chamfer(solid, d=bevel, edges="top bottom")
    tool = s3d.at(s3d.box("groove", w=groove_w, d=d+bevel, h=groove_depth+bevel), z=h-groove_depth)
    solid = s3d.cut(solid, tool)
    s3d.material(solid, "plastic", color="#303034")
    return s3d.group("top_tier", solid)
