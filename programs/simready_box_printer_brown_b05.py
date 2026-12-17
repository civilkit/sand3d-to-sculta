# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_printer_brown_b05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_printer_brown_b05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_printer_brown_b05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    body = s3d.at(box_body(), x=0, y=0, z=0)
    return s3d.assembly("box", body)


def box_body(w=225.2, d=279.5, h=256.1, edge_r=1.2):
    body = s3d.box("carton", w=w, d=d, h=h)
    body = s3d.fillet(body, r=edge_r)
    s3d.material(body, kind="paper" if False else "plastic", color="#a58a64", roughness=0.9)
    return s3d.group("box_body", body)
