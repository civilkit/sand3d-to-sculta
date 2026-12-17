# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_large_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_large_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_large_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    core = s3d.at(middle(), x=0.5, y=0, z=0)
    return s3d.assembly("block", core)


def middle(w=950, d=1042, h=539.7, ledge=98):
    core = s3d.at(s3d.box("middle", w=w, d=d, h=h-ledge), z=ledge/2)
    s3d.material(core, "concrete", color="#888888")
    bottom = s3d.at(bottom_slab(), x=0, y=0, z=0)
    top = s3d.at(top_slab(), x=0, y=0, z=h-ledge)
    core = s3d.join(core, *bottom.children, *top.children)
    return s3d.group("middle", core, bottom, top)


def bottom_slab(w=988, d=1068, h=98):
    slab = s3d.box("bottom_slab", w=w, d=d, h=h)
    s3d.material(slab, "concrete", color="#888888")
    return s3d.group("bottom_slab", slab)


def top_slab(w=988, d=1068, h=98):
    slab = s3d.box("top_slab", w=w, d=d, h=h)
    s3d.material(slab, "concrete", color="#888888")
    return s3d.group("top_slab", slab)
