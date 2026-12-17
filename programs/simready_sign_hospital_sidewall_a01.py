# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-sign_hospital_sidewall_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "sign_hospital_sidewall_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/sign_hospital_sidewall_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def divider():
    board = s3d.at(flat_board(), y=-157.1)
    return s3d.assembly("divider", board)


def flat_board(w=10.5, d=314.2, h=260.2, corner_r=15, strip_y=130.1):
    board = s3d.extrude("board", s3d.rect(w=d, d=h, r=corner_r), h=w, both=True)
    board = s3d.at(board, rx=90, rz=90, z=h / 2)
    s3d.material(board, "plastic", color="#dadbd8")
    strip = s3d.at(edge_strip(), y=strip_y)
    return s3d.group("flat_board", board, strip)


def edge_strip(w=24.5, d=54, h=260.2):
    strip = s3d.box("strip", w=w, d=d, h=h)
    s3d.material(strip, "plastic", color="#b3b5b3")
    return s3d.group("edge_strip", strip)
