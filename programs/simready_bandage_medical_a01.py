# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-bandage_medical_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "bandage_medical_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/bandage_medical_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    # Measured case and lid lower-face placements in the world.
    case_placed = s3d.at(case(), x=0.08, y=-0.52, z=0.32)
    lid_placed = s3d.at(lid(), x=0.08, y=-0.52, z=40.9)
    return s3d.assembly("box", case_placed, lid_placed)


def case(w=49.4, d=51.88, h=41.3, t=1, r=0.7, flange=9):
    body = s3d.extrude("walls", s3d.rect(w=w, d=d, r=r), h=h)
    cavity = s3d.at(s3d.box("interior", w=w-2*t, d=d-2*t, h=h), z=t)
    body = s3d.cut(body, cavity)
    rim = s3d.extrude("rim", s3d.rect(w=w, d=d, r=r), h=t)
    tool = s3d.at(s3d.box("rim_opening", w=w-2*flange, d=d-2*t, h=3*t), z=-t)
    rim = s3d.cut(rim, tool)
    rim = s3d.at(rim, z=h-t)
    body = s3d.join(body, rim)
    s3d.material(body, kind="plastic", color="#e6e6e6")
    return s3d.group("case_group", body)


def lid(w=48.8, d=50.8, h=1.8, t=1, r=0.5, lip_w=30):
    plate = s3d.at(s3d.extrude("lid", s3d.rect(w=w, d=d, r=r), h=t), z=h-t)
    lip = s3d.box("lip", w=lip_w, d=d-2*t, h=h)
    opening = s3d.at(s3d.box("lip_opening", w=lip_w-2*t, d=d-4*t, h=2*h), z=-t)
    lip = s3d.cut(lip, opening)
    plate = s3d.join(plate, lip)
    s3d.material(plate, kind="plastic", color="#e6e6e6")
    return s3d.group("lid_group", plate)
