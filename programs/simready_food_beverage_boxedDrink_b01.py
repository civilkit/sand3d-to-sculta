# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_boxedDrink_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_boxedDrink_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_boxedDrink_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body_placed = s3d.at(body(), x=-1.3, y=1, z=0.1)
    return s3d.assembly("enclosure", body_placed)


def body(w=40.76, d=45.92, h=102.7, c=8, r=1.5):
    sections = []
    for z, width, depth, corner in [(0,30,35,2), (4,35,39,3), (14,39,44,7), (26,w,d,c), (h/2,w,d,c), (77,w,d,c), (91,39,45,7), (99,34,41,3), (h,32,37,2)]:
        x = width / 2
        y = depth / 2
        profile = s3d.poly([(-x+corner,-y),(x-corner,-y),(x,-y+corner),(x,y-corner),(x-corner,y),(-x+corner,y),(-x,y-corner),(-x,-y+corner)], fillet=r)
        sections.append(s3d.at(profile, z=z))
    solid = s3d.loft("body", *sections)
    s3d.material(solid, "plastic", color="#e6e6e6")
    return s3d.group("body_group", solid)
