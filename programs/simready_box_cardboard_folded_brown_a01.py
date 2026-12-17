# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_folded_brown_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_folded_brown_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_folded_brown_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def slitted_sheet():
    placed = s3d.at(sheet(), y=0.7693)
    return s3d.assembly("slitted_sheet", placed)


def sheet(w=667, d=890.1, h=6, slit_w=8, slit_l=240, slit_x=67):
    plate = s3d.box("sheet", w=w, d=d, h=h)
    tool = s3d.box("slit", w=slit_w, d=slit_l, h=h*3)
    first = s3d.at(tool, x=slit_x, y=(d-slit_l)/2, z=-h)
    second = s3d.at(s3d.copy(first), y=-(d-slit_l)/2)
    plate = s3d.cut(plate, first, second)
    s3d.material(plate, kind="plastic", color="#999999", roughness=0.8)
    return s3d.group("sheet_group", plate)
