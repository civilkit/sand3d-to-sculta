# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mango():
    fruit = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("mango", fruit)


def fruit_body(h=120.1, bottom_y=-82.76, top_y=73.64, slope=0.10, center_z=59, tip_x=17, recess_y=69):
    sections = []
    for y, width, height, x in [(bottom_y, h/1000, h/1000, 2), (-79,40,34,2), (-70,69,61,1), (-60,88,80,-1), (-37,114,103,-2), (5,131,118,-1), (41,116,103,3), (61,77,73,9), (69,42,45,15), (top_y,h/1000,h/1000,tip_x)]:
        sections.append(s3d.station(z=-y, w=width, d=height, x=x, y=center_z+slope*min(y,29)))
    skin = s3d.loft("fruit_skin", *reversed(sections))
    skin = s3d.at(skin, rx=90)
    recess = s3d.at(s3d.sphere("stem_recess", d=tip_x), x=-tip_x, y=recess_y, z=recess_y)
    skin = s3d.cut(skin, recess)
    s3d.material(skin, kind="plastic", color="#d8a32b", roughness=0.48)
    return s3d.group("fruit_body", skin)
