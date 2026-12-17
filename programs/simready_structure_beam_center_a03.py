# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_center_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_center_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_center_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def recessed_panel():
    body = s3d.at(panel(), z=0)
    pegs = s3d.at(pocket_pegs(), x=151, z=98)
    twin = s3d.transform(s3d.copy(pegs), mirror="x")
    return s3d.assembly("recessed_panel", body, pegs, twin)


def panel(w=600, d=270, h=1900, edge_r=14, opening_w=498, floor_y=35, corner_r=30, end_h=300, slot_h=141, central_h=652, bottom_z=50, slot_z=400, central_z=591, upper_slot_z=1293, upper_z=1550):
    body = s3d.box("panel", w=w, d=d, h=h)
    body = s3d.fillet(body, r=edge_r)
    for z, height in ((bottom_z,end_h),(slot_z,slot_h),(central_z,central_h),(upper_slot_z,slot_h),(upper_z,end_h)):
        tool = s3d.extrude("recess", s3d.rect(w=opening_w, d=height, r=corner_r), h=d/2-floor_y+corner_r)
        tool = s3d.fillet(tool, r=corner_r, edges="bottom")
        tool = s3d.at(tool, y=floor_y, z=z+height/2, rx=-90)
        other = s3d.transform(s3d.copy(tool), mirror="y")
        body = s3d.cut(body, tool, other)
    s3d.material(body, kind="painted_metal", color="#858585")
    return s3d.group("panel", body)


def pocket_pegs(peg_d=28, collar_d=40, length=55, collar_h=8, floor_y=35, rows=(20,184,369,1265,1520,1683)):
    solids = []
    for z in rows:
        peg = s3d.cylinder("peg", d=peg_d, h=length)
        collar = s3d.cylinder("collar", d=collar_d, h=collar_h)
        peg = s3d.join(peg, collar)
        s3d.material(peg, kind="steel", color="#929292")
        peg = s3d.at(peg, y=floor_y-1, z=z, rx=-90)
        reverse = s3d.transform(s3d.copy(peg), mirror="y")
        solids.extend((peg, reverse))
    return s3d.group("pocket_pegs", *solids)
