# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_white_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_white_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_white_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slotted_sheet():
    placed = s3d.at(sheet(), y=0.769)
    return s3d.assembly("slotted_sheet", placed)


def sheet(w=667, d=890.1, h=6, slit_w=8, bridge=410, slit_x=67):
    plate = s3d.box("sheet", w=w, d=d, h=h)
    tool = s3d.box("slit", w=slit_w, d=(d-bridge)/2+slit_w, h=h*3)
    first = s3d.at(tool, x=slit_x, y=(d+bridge)/4, z=-h)
    second = s3d.at(s3d.copy(first), y=-(d+bridge)/4)
    plate = s3d.cut(plate, first, second)
    s3d.material(plate, "aluminium", color="#999999")
    return s3d.group("sheet", plate)
