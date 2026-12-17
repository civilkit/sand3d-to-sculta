# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_milk_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_milk_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_milk_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    body_placed = s3d.at(body(), x=-2, y=-1, z=0.5)
    gable_placed = s3d.at(gable(), x=-2, z=210.5)
    return s3d.assembly("carton", body_placed, gable_placed)


def body(w=80, d=80, h=212, end_w=68, end_d=66):
    solid = s3d.loft("carton_body",
        s3d.station(z=0, w=end_w, d=end_d, n=6.7),
        s3d.station(z=4, w=72, d=71, n=5.1),
        s3d.station(z=23, w=77, d=76, n=3.5),
        s3d.station(z=64, w=79, d=79, n=3.1),
        s3d.station(z=h/2, w=w, d=d, n=3),
        s3d.station(z=h-64, w=79, d=79, n=3.1),
        s3d.station(z=h-23, w=77, d=76, n=3.5),
        s3d.station(z=h-5, w=73, d=72, n=4.7),
        s3d.station(z=h, w=end_w, d=end_d, n=6.7))
    s3d.material(solid, "plastic", color="#f2eee2")
    return s3d.group("body_group", solid)


def gable(w=68, d=68, h=55, roof_h=37, seam=2):
    profile = s3d.poly([(-d/2,0), (d/2,0), (seam/2,roof_h), (seam/2,h), (-seam/2,h), (-seam/2,roof_h)])
    solid = s3d.at(s3d.extrude("folded_roof", profile, h=w, both=True), rx=90, rz=90)
    s3d.material(solid, "plastic", color="#f2eee2")
    cap_placed = s3d.at(cap(), y=21, z=20, rx=-42)
    return s3d.group("gable_group", solid, cap_placed)


def cap(diameter=22, height=3):
    solid = s3d.cylinder("screw_cap", d=diameter, h=height)
    s3d.material(solid, "plastic", color="#fafafa")
    return s3d.group("cap_group", solid)
