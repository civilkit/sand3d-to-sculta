# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_boxedDrink_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_boxedDrink_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_boxedDrink_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def folded_carton():
    base = s3d.at(body(), y=1)
    return s3d.assembly("folded_carton", base)


def body(w=40.78, d=52, h=102, r=1.2):
    solid = s3d.extrude("carton", s3d.rect(w, d, r=r), h=h)
    solid = s3d.fillet(solid, r=0.7, edges="bottom")
    s3d.material(solid, "plastic", color="#dedbd2")
    lid = s3d.at(folded_top(), y=-0.3, z=78)
    return s3d.group("body", solid, lid)


def folded_top(w=40.78, d=62, h=27, shoulder=23, thickness=3, tip=1.8):
    roof = s3d.extrude("folded_roof", s3d.poly([(-w/2, shoulder-1), (w/2, shoulder-1), (w/2, shoulder+1), (0, h), (-w/2, shoulder+1)]), h=d)
    roof = s3d.at(roof, y=d/2, rx=90)
    roof = s3d.fillet(roof, r=0.8)
    flap = s3d.loft("end_fold", s3d.station(z=0, w=tip, d=thickness, y=d/2-thickness/2, n=2), s3d.station(z=6, w=9, d=thickness+2, y=d/2-thickness/2, n=2), s3d.station(z=15, w=24, d=thickness+3, y=d/2-thickness/2, n=2), s3d.station(z=shoulder, w=37, d=thickness+2, y=d/2-thickness/2, n=2))
    other = s3d.transform(s3d.copy(flap), mirror="y")
    top = s3d.join(roof, flap, other)
    s3d.material(top, "plastic", color="#dedbd2")
    return s3d.group("folded_top", top)
