# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_t01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_t01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_t01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def fruit_body(sections=((-80,23,24,6),(-74,11,39,16),(-59,-4,41,28),(-30,-18,35,32),(0,-20,33,32),(30,-12,35,32),(60,5,32,25),(74,17,9,7),(76,18,1,1)), crown=16.5, full_h=32, tip_center=12):
    profiles = []
    for x,y,w,h in sections:
        center = crown-(full_h-h)/4
        if x > 0:
            center = max(tip_center, center)
        outline = s3d.spline([(-center-h*a/2, y+w*b/2) for a,b in ((1,-0.24),(0.7,0.5),(-0.5,1),(-1,-0.1),(0,-1))], closed=True)
        profiles.append(s3d.at(outline, z=x))
    fruit = s3d.at(s3d.loft("fruit", *profiles), ry=90)
    s3d.material(fruit, "plastic", color="#e5c43c")
    stem = s3d.at(stalk(), x=0, y=0, z=0)
    return s3d.group("fruit_body", fruit, stem)


def stalk(sections=((-80,25,14,6,10),(-87,37,11,6,9),(-95,46,7,7,11),(-100,46,4,4,12),(-103,42,3,3,18),(-105,41,1,1,19))):
    profiles = []
    for x,y,w,h,z in sections:
        outline = s3d.spline([(-z-h*a/2, y+w*b/2) for a,b in ((1,0.7),(0,1),(-1,-0.7),(0,-1))], closed=True)
        profiles.append(s3d.at(outline, z=x))
    stem = s3d.at(s3d.loft("stalk", *profiles), ry=90)
    s3d.material(stem, "plastic", color="#928341")
    return s3d.group("stalk", stem)
