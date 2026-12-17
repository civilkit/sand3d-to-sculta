# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_wall_column_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_wall_column_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_wall_column_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def post():
    base = s3d.at(foot(), z=0)
    return s3d.assembly("post", base)


def foot(w=729, d=729, h=86, r=20, shaft_z=79):
    plate = s3d.extrude("plate", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(plate, kind="painted_metal", color="#777b7d")
    upright = s3d.at(shaft(), z=shaft_z)
    return s3d.group("foot", plate, upright)


def shaft(w=650, d=650, h=8420):
    upright = s3d.box("upright", w=w, d=d, h=h)
    s3d.material(upright, kind="painted_metal", color="#777b7d")
    return s3d.group("shaft", upright)
