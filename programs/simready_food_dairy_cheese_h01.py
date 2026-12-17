# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_dairy_cheese_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_dairy_cheese_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_dairy_cheese_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def wedge():
    body = s3d.at(wedge_body(), z=0)
    return s3d.assembly("wedge", body)


def wedge_body(h=67, base=1.5, bevel=3, tip_w=3.5, tip_y=-53.5, shoulder=43.5, shoulder_y=40, rear_y=54):
    outline = s3d.spline([(-tip_w, tip_y), (-9, -40), (-21, -10), (-33, 12), (-37, 23), (-41, 31), (-43, shoulder_y), (-34, 47), (-6, 53), (12, rear_y), (39, 46), (shoulder, shoulder_y), (36.5, 20), (22, -10), (10, -40), (tip_w, tip_y)], closed=True)
    body = s3d.extrude("stone", outline, h=h)
    body = s3d.fillet(body, r=bevel, edges="top bottom")
    body = s3d.at(body, z=base)
    s3d.material(body, kind="concrete", color="#b9b5ad")
    return s3d.group("wedge_body", body)
