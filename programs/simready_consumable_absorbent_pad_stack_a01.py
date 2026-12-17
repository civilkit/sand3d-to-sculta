# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_absorbent_pad_stack_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_absorbent_pad_stack_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_absorbent_pad_stack_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def layered_slab():
    base = s3d.at(layered_base(), x=0, y=0, z=0)
    return s3d.assembly("layered_slab", base)


def layered_base(w=400, d=472, h=56, setback=1, pitch=14, ledge_h=11):
    core = s3d.box("core", w=w-setback*2, d=d-setback*2, h=h)
    for i in range(4):
        ledge = s3d.at(s3d.box("layer", w=w, d=d, h=ledge_h), z=i*pitch)
        core = s3d.join(core, ledge)
    s3d.material(core, kind="steel", color="#72777a", roughness=0.65)
    panel = s3d.at(top_panel(), x=100.5, y=0, z=h-1)
    twin = s3d.transform(s3d.copy(panel), mirror="x")
    return s3d.group("layered_base", core, panel, twin)


def top_panel(w=199, d=472, h=7, bevel=3):
    panel = s3d.box("panel", w=w, d=d, h=h)
    panel = s3d.chamfer(panel, d=bevel, edges="top")
    s3d.material(panel, kind="steel", color="#72777a", roughness=0.65)
    return s3d.group("top_panel", panel)
