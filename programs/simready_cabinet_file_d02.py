# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cabinet_file_d02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cabinet_file_d02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cabinet_file_d02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cabinet():
    body = s3d.at(cabinet_shell(), x=-39, y=38, z=0)
    return s3d.assembly("cabinet", body)


def cabinet_shell(w=522, d=372, h=876.8, base=13, r=44, wall=9, back=5, recess=18, floor=58, ceiling=832, lip=22, foot_w=75, foot_pitch=317, turn=-1.2):
    outer = s3d.extrude("rounded_case", s3d.rect(w=w, d=h-base, r=r), h=d)
    outer = s3d.at(outer, y=d/2, z=(h+base)/2, rx=90)
    cavity = s3d.extrude("interior", s3d.rect(w=w-2*wall, d=ceiling-floor, r=3), h=d-back-recess)
    cavity = s3d.at(cavity, y=d/2-recess, z=(ceiling+floor)/2, rx=90)
    mouth = s3d.extrude("front_opening", s3d.rect(w=w-2*wall, d=h-2*lip, r=r-wall), h=recess+1)
    mouth = s3d.at(mouth, y=d/2+1, z=h/2, rx=90)
    outer = s3d.cut(outer, cavity, mouth)
    feet = s3d.at(s3d.box("feet", w=foot_w, d=d-28, h=base+1), on=s3d.grid(nx=2, px=foot_pitch))
    outer = s3d.join(outer, feet)
    s3d.material(outer, "painted_metal", color="#858783")
    lower = s3d.at(lower_shelf(), x=0, y=-recess/2, z=303)
    upper = s3d.at(upper_shelf(), x=0, y=-recess/2, z=576)
    return s3d.transform(s3d.group("cabinet_shell", outer, lower, upper), rz=turn)


def lower_shelf(w=506, d=350, h=12):
    shelf = s3d.box("lower_shelf", w=w, d=d, h=h)
    s3d.material(shelf, "painted_metal", color="#858783")
    return s3d.group("lower_shelf", shelf)


def upper_shelf(w=506, d=350, h=12):
    shelf = s3d.box("upper_shelf", w=w, d=d, h=h)
    s3d.material(shelf, "painted_metal", color="#858783")
    return s3d.group("upper_shelf", shelf)