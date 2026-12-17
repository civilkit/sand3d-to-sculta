# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_multiDepth_brown_b11).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_multiDepth_brown_b11" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_multiDepth_brown_b11, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banded_block():
    body = s3d.at(block_body(), z=0)
    return s3d.assembly("banded_block", body)


def block_body(w=457, d=458, h=293, seam=1.5, recess=1, levels=(163,218,258)):
    core = s3d.box("body", w=w, d=d, h=h)
    for level in levels:
        outer = s3d.box("seam_outer", w=w+recess*2, d=d+recess*2, h=seam)
        inner = s3d.at(s3d.box("seam_inner", w=w-recess*2, d=d-recess*2, h=seam*3), z=-seam)
        tool = s3d.cut(outer, inner)
        core = s3d.cut(core, s3d.at(tool, z=level-seam/2))
    s3d.material(core, "concrete", color="#888888")
    cap = s3d.at(sloped_top(), z=h-2)
    return s3d.group("block_body", core, cap)


def sloped_top(w=457, d=458, h=16, trough_x=135, trough_y=-20, depth=11, mouth_w=310, floor_w=8, floor_d=20):
    cap = s3d.box("cap", w=w, d=d, h=h-2)
    tool = s3d.loft("trough", s3d.station(z=h-2-depth, w=floor_w, d=floor_d, x=trough_x, y=trough_y, n=100), s3d.station(z=h, w=mouth_w, d=d, x=trough_x/2, y=0, n=100))
    cap = s3d.cut(cap, tool)
    s3d.material(cap, "concrete", color="#dedede")
    return s3d.group("sloped_top", cap)
