# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_tomato_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_tomato_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_tomato_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tomato():
    fruit = s3d.at(fruit_body(), x=-0.9, y=-0.5)
    crown = s3d.at(leafy_crown(), x=-1, z=36.5)
    return s3d.assembly("tomato", fruit, crown)


def fruit_body(w=58, d=57, h=43, bottom=0.3, fullness=2.05, turn=72, shift=0.6):
    fruit = s3d.loft("fruit", s3d.station(z=bottom, w=15, d=18), s3d.station(z=3, w=37, d=36, x=shift, y=shift), s3d.station(z=6, w=44, d=44, x=shift, y=shift), s3d.station(z=12, w=53, d=52, x=shift, y=shift), s3d.station(z=17, w=57, d=56), s3d.station(z=23, w=w, d=d, n=fullness), s3d.station(z=28, w=56, d=56, n=fullness), s3d.station(z=34, w=52, d=52, n=fullness), s3d.station(z=39, w=42, d=43, x=-1), s3d.station(z=h, w=24, d=23, x=-4), s3d.station(z=h-3, w=3, d=3))
    fruit = s3d.at(fruit, rz=turn)
    s3d.material(fruit, "glossy_plastic", color="#cd3021", roughness=0.38)
    return s3d.group("fruit_body_group", fruit)


def leafy_crown(w=49, d=48, h=10, thickness=1):
    leaves = []
    for angle, length, tip, peak in [(18,26,1.5,6), (105,27,0.5,5), (148,25,4.5,7), (198,24,4.5,8), (286,25,2.5,8), (337,25,7.5,9)]:
        leaf = sepal(length=length, width=9, rise=h, thickness=thickness, tip=tip, peak=peak)
        leaves.append(s3d.at(leaf, on=s3d.ring(n=1, r=0, start=angle+90)))
    stem_placed = s3d.at(stem(), x=-0.8, y=0.5, z=4.7)
    return s3d.group("leafy_crown_group", leaves, stem_placed)


def sepal(length, width, rise, thickness, tip, peak):
    leaf = s3d.loft("sepal", s3d.station(z=0, w=2, d=thickness), s3d.station(z=length*0.35, w=width, d=thickness, y=peak-rise*0.4-thickness/2), s3d.station(z=length*0.65, w=width*0.7, d=thickness, y=peak-rise*0.4-thickness/2), s3d.station(z=length, w=0.2, d=thickness, y=tip-rise*0.4))
    leaf = s3d.at(leaf, rx=90, z=rise*0.4)
    s3d.material(leaf, "plastic", color="#3d6424", roughness=0.6)
    return leaf


def stem(w=3, d=3, h=9.8, lean=0.7):
    solid = s3d.loft("stem", s3d.station(z=0, w=w, d=d, n=2.4), s3d.station(z=h*0.8, w=w, d=d, y=-lean, n=2.4), s3d.station(z=h, w=w*0.5, d=d*0.5, y=-lean))
    s3d.material(solid, "plastic", color="#47682b", roughness=0.7)
    return s3d.group("stem_group", solid)
