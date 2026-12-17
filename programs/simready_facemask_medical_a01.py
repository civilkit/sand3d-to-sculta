# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-facemask_medical_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "facemask_medical_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/facemask_medical_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def block():
    part = s3d.at(rectangular_block(), x=0, y=0, z=0)
    return s3d.assembly("block", part)


def rectangular_block(w=180.6, d=100.4, h=70.11, t=1):
    outer = s3d.box("enclosure", w=w, d=d, h=h)
    cavity = s3d.at(s3d.box("cavity", w=w-2*t, d=d-2*t, h=h-2*t), z=t)
    outer = s3d.cut(outer, cavity)
    s3d.material(outer, kind="plastic", color="#999999")
    return s3d.group("rectangular_block", outer)
