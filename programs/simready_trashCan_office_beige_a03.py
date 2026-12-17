# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-trashCan_office_beige_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "trashCan_office_beige_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/trashCan_office_beige_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bin():
    part = s3d.at(bin_shell(), x=-2.664, y=2.883, rz=-0.55)
    return s3d.assembly("bin", part)


def bin_shell(w=272, d=370, h=500, base_w=230, base_d=336, r=32, t=2, bottom=4, lip_w=300, lip_d=400, lip_h=10):
    outer = s3d.loft("walls", s3d.at(s3d.rect(w=base_w, d=base_d, r=r), z=0), s3d.at(s3d.rect(w=w, d=d, r=r), z=h))
    inner = s3d.loft("inside", s3d.at(s3d.rect(w=base_w-2*t, d=base_d-2*t, r=r-t), z=bottom), s3d.at(s3d.rect(w=w-2*t, d=d-2*t, r=r-t), z=h+t))
    outer = s3d.cut(outer, inner)
    lip = s3d.extrude("lip", s3d.rect(w=lip_w, d=lip_d, r=r+(lip_w-w)/2), h=lip_h)
    lip = s3d.at(lip, z=h-lip_h)
    lip = s3d.cut(lip, s3d.at(s3d.extrude("mouth", s3d.rect(w=w-2*t, d=d-2*t, r=r-t), h=lip_h+2*t), z=h-lip_h-t))
    outer = s3d.join(outer, lip)
    s3d.material(outer, kind="plastic", color="#727575")
    return s3d.group("bin_shell", outer)