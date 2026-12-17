# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-light_head_bed_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "light_head_bed_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/light_head_bed_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def channel_housing():
    body = s3d.at(housing(), x=35.8, y=-14.1, z=1.4)
    cap = s3d.at(end_cap(), x=-315.8, y=-14.1, z=1.4)
    twin = s3d.transform(s3d.copy(cap), mirror="x", x=71.6)
    return s3d.assembly("channel_housing", body, cap, twin)


def housing(w=696.2, h=76.2, cy=-14.1, cz=39.5, back=-54, shoulder=-28, lip=27, root=13, crest=78):
    upper = [(back,40), (back,56), (shoulder,67), (-25,71), (4,crest), (10,75), (26,76), (lip,65), (20,64), (14,59), (11,53), (14,51), (25,51), (lip,49), (root,49), (root,40)]
    pts = [(y-cy, z-cz) for y,z in upper]
    pts += [(y-cy, cz-z) for y,z in reversed(upper)]
    solid = s3d.extrude("extrusion", s3d.poly(pts), h=w)
    solid = s3d.at(solid, x=-w/2, z=h/2, rx=90, rz=90)
    s3d.material(solid, "aluminium", color="#8b8d8e")
    return s3d.group("housing_group", solid)


def end_cap(w=9, h=76.2, cy=-14.1, cz=39.5):
    upper = [(-57,40), (-57,56), (-40,65), (-15,72), (8,76), (25,77), (26,40)]
    pts = [(y-cy, z-cz) for y,z in upper]
    pts += [(y-cy, cz-z) for y,z in reversed(upper)]
    cap = s3d.extrude("cap", s3d.poly(pts), h=w)
    cap = s3d.at(cap, x=-w/2, z=h/2, rx=90, rz=90)
    s3d.material(cap, "plastic", color="#77797a")
    return s3d.group("end_cap_group", cap)
