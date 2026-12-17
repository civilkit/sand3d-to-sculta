# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tape_safety_white_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tape_safety_white_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tape_safety_white_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def arrow():
    plate = s3d.at(arrow_plate(), y=0.04053, z=9.7295)
    return s3d.assembly("arrow", plate)


def arrow_plate(w=136.3, d=138.5, h=1.001, tail_w=68, shoulder_y=1):
    outline = s3d.poly([(0, d / 2), (w / 2, shoulder_y), (tail_w / 2, shoulder_y), (tail_w / 2, -d / 2), (-tail_w / 2, -d / 2), (-tail_w / 2, shoulder_y), (-w / 2, shoulder_y)])
    plate = s3d.extrude("plate", outline, h=h)
    s3d.material(plate, "painted_metal", color="#999999")
    return s3d.group("arrow_plate", plate)
