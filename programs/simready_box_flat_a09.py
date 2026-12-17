# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_flat_a09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_flat_a09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_flat_a09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(box_body(), x=-1.4, y=-2.2, z=1)
    return s3d.assembly("carton", body)


def box_body(w=313, d=316, h=159.4, t=3):
    outer = s3d.box("cardboard", w=w, d=d, h=h)
    inner = s3d.at(s3d.box("cavity", w=w-2*t, d=d-2*t, h=h-2*t), z=t)
    outer = s3d.cut(outer, inner)
    s3d.material(outer, "paper" if False else "plastic", color="#a4855b", roughness=0.9)
    band = s3d.at(sealing_band(), z=h-20)
    return s3d.group("box_body", outer, band)


def sealing_band(w=30, d=317, h=22, t=1.6):
    top = s3d.at(s3d.box("tape_top", w=w, d=d, h=t), z=h-t)
    end = s3d.at(s3d.box("tape_end", w=w, d=t, h=h), y=(d-t)/2)
    other = s3d.at(s3d.copy(end), y=-(d-t)/2)
    tape = s3d.join(top, end, other)
    s3d.material(tape, "plastic", color="#b1966d", roughness=0.65)
    return s3d.group("sealing_band", tape)