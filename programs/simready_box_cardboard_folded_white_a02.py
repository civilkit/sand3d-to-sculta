# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_white_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_white_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_white_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet_stack():
    stack = s3d.at(layered_stack(), x=0, y=0, z=1)
    return s3d.assembly("sheet_stack", stack)


def layered_stack(w=666, d=882, h=104, layers=5, groove=1.4, inset=2):
    core = s3d.box("stack_core", w=w-inset*2, d=d-inset*2, h=h)
    pitch = h/layers
    for index in range(layers):
        sheet = s3d.at(s3d.box("sheet", w=w, d=d, h=pitch-groove), z=index*pitch)
        core = s3d.join(core, sheet)
    s3d.material(core, kind="birch", color="#a99980", roughness=0.8)
    return s3d.group("layered_stack", core)
