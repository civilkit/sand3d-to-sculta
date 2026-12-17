# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cushion():
    placed = s3d.at(cushion_body(), x=-4.621, y=0.8, z=0.565)
    return s3d.assembly("cushion", placed)


def cushion_body(w=184.7, d=119, h=48.47, shoulder=65, neck=45, tip=81, shoulder_h=25, neck_h=42, tip_h=7, shoulder_d=102, neck_d=96, tip_d=111, edge=0.8, n=1.8):
    sections = []
    for x, height, depth in [(-w/2, edge, d), (-tip, tip_h, tip_d), (-shoulder, shoulder_h, shoulder_d), (-neck, neck_h, neck_d), (0, h, neck_d), (neck, neck_h, neck_d), (shoulder, shoulder_h, shoulder_d), (tip, tip_h, tip_d), (w/2, edge, d)]:
        sections.append(s3d.station(z=x+w/2, w=height, d=depth, n=n))
    body = s3d.loft("padded_fabric", *sections)
    body = s3d.at(body, ry=90, x=-w/2, z=h/2)
    s3d.material(body, "fabric", color="#b9b4a8")
    return s3d.group("cushion_body", body)
