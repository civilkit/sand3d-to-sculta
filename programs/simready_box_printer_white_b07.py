# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_printer_white_b07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_printer_white_b07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_printer_white_b07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    placed = s3d.at(box_shell(), y=0.26)
    return s3d.assembly("carton", placed)


def box_shell(w=224, d=306, h=146, t=2, r=1.8):
    outer = s3d.box("carton_skin", w=w, d=d, h=h)
    outer = s3d.fillet(outer, r=r)
    inner = s3d.at(s3d.box("interior", w=w-2*t, d=d-2*t, h=h-2*t), z=t)
    skin = s3d.cut(outer, inner)
    s3d.material(skin, kind="paper" if False else "plastic", color="#a68b65", roughness=0.85)
    return s3d.group("box_shell", skin)