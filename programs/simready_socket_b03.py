# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-socket_b03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "socket_b03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/socket_b03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    placed = s3d.at(slab(), x=8.561, y=1.711, z=0)
    return s3d.assembly("panel", placed)


def slab(w=99.9, d=17.08, h=100, base_d=14, seam=0.35, overlap=0.1, crescent_w=8, crescent_h=13, recess=2.5, crescent_z=90):
    base = s3d.at(s3d.box("backing", w=w, d=base_d, h=h), y=-(d-base_d)/2)
    tool = crescent(w=crescent_w, h=crescent_h, depth=recess+overlap)
    tool = s3d.at(tool, y=-d/2-overlap, z=crescent_z, rx=-90)
    base = s3d.cut(base, tool)
    faces = []
    for row, divisions in ((0,4),(1,4)):
        for col in range(divisions):
            if row == 1 and col == 1:
                continue
            span = 2 if row == 1 and col == 0 else 1
            face = s3d.box("tile", w=w*span/4-seam, d=d-base_d+overlap, h=h/2-seam/2)
            face = s3d.at(face, x=-w/2+(col+span/2)*w/4, y=base_d/2-overlap/2, z=row*(h/2+seam/2))
            faces.append(face)
    s3d.material(base, kind="plastic", color="#e6e6e6")
    for face in faces:
        s3d.material(face, kind="plastic", color="#e6e6e6")
    return s3d.group("slab", base, faces)


def crescent(w, h, depth):
    outer = s3d.extrude("crescent", s3d.ellipse(w=w, d=h), h=depth)
    inner = s3d.extrude("crescent_inner", s3d.ellipse(w=w, d=h), h=depth*2)
    inner = s3d.at(inner, x=-w/4, y=-h/6, z=-depth/2)
    return s3d.cut(outer, inner)
