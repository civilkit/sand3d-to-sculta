# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_brown_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_brown_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_brown_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def stacked_slab():
    panel = s3d.at(slotted_stack(), x=3, y=14.8, rz=-0.85)
    return s3d.assembly("stacked_slab", panel)


def slotted_stack(w=880, d=660, h=103.7, slot_l=235, slot_w=8, slot_y=66):
    slab = s3d.box("stack", w=w, d=d, h=h)
    tool = s3d.at(s3d.box("end_slot", w=slot_l, d=slot_w, h=h), x=(w-slot_l)/2, y=slot_y)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    slab = s3d.cut(slab, tool, twin)
    s3d.material(slab, "pine", color="#99958a")
    return s3d.group("slotted_stack", slab)
