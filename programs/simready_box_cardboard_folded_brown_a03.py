# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_brown_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_brown_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_brown_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slotted_stack():
    stack = s3d.at(layered_stack(), x=-6, y=3, rz=-0.45)
    return s3d.assembly("slotted_stack", stack)


def layered_stack(w=885, d=666, h=104, slot_l=235, slot_w=7, slot_y=68, groove_depth=2, groove_h=2, layers=7):
    solid = s3d.box("stack", w=w, d=d, h=h)
    tool = s3d.at(s3d.box("end_slot", w=slot_l + slot_w, d=slot_w, h=h + slot_w), x=(w-slot_l)/2, y=slot_y, z=-slot_w/2)
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    solid = s3d.cut(solid, tool, opposite)
    for level in range(1, layers):
        outer = s3d.box("groove_tool", w=w+groove_depth, d=d+groove_depth, h=groove_h)
        inner = s3d.at(s3d.box("groove_core", w=w-2*groove_depth, d=d-2*groove_depth, h=groove_h*2), z=-groove_h/2)
        rim = s3d.cut(outer, inner)
        rim = s3d.at(rim, z=h*level/layers-groove_h/2)
        solid = s3d.cut(solid, rim)
    s3d.material(solid, kind="rubber", color="#555555")
    return s3d.group("layered_stack", solid)
