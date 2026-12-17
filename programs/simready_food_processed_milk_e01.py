# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body = s3d.at(gabled_body(), x=0, y=0, z=0)
    return s3d.assembly("carton", body)


def gabled_body(w=80, d=80, wall_h=159, h=245, shoulder_x=26, shoulder_z=197, neck_x=13, neck_z=224, ridge_w=2):
    outline = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, wall_h), (shoulder_x, shoulder_z), (neck_x, neck_z), (ridge_w/2, h), (-ridge_w/2, h), (-neck_x, neck_z), (-shoulder_x, shoulder_z), (-w/2, wall_h)])
    body = s3d.extrude("body", outline, h=d)
    body = s3d.at(body, rx=90, y=d/2)
    s3d.material(body, "plastic", color="#b5b3ac")
    strip = s3d.at(ridge_strip(), x=0, y=0, z=h-ridge_w)
    return s3d.group("gabled_body", body, strip)


def ridge_strip(w=2, d=80, h=22, r=0.8):
    strip = s3d.box("ridge_seal", w=w, d=d, h=h)
    strip = s3d.fillet(strip, r=r, edges="top")
    s3d.material(strip, "plastic", color="#b5b3ac")
    return s3d.group("ridge_strip", strip)
