# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_eggplant_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_eggplant_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_eggplant_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def eggplant():
    body_placed = s3d.at(body(), x=0, y=0)
    collar_placed = s3d.at(collar(), y=-112, z=15)
    return s3d.assembly("eggplant", body_placed, collar_placed)


def body(sections=((140, 1, 65), (133, 46, 65), (118, 74, 65), (75, 99, 61), (41, 106, 56), (5, 102, 51), (-43, 84, 45), (-90, 70, 48), (-120, 60, 51), (-138, 28, 51)), n=1.9):
    solid = s3d.loft("fruit", *[s3d.station(z=-y, w=w, d=w, y=c, n=n) for y, w, c in sections])
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "glossy_plastic", color="#351242", roughness=0.27)
    return s3d.group("body_group", solid)


def collar(w=67, d=51, h=68):
    solid = s3d.loft("calyx", s3d.station(z=0, w=18, d=18), s3d.station(z=d*0.3, w=w*0.85, d=h*0.85), s3d.station(z=d*0.65, w=w, d=h), s3d.station(z=d, w=w*0.92, d=h*0.92))
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "plastic", color="#41602b", roughness=0.6)
    stem_placed = s3d.at(stem(), y=-43, z=32.5)
    return s3d.group("collar_group", solid, stem_placed)


def stem(w=17, d=40.8, h=23):
    solid = s3d.loft("stalk", s3d.station(z=0, w=8, d=8, y=-h*0.75), s3d.station(z=d, w=w, d=w, y=-h*0.3))
    solid = s3d.at(solid, rx=-90, y=-d/2)
    s3d.material(solid, "plastic", color="#566536", roughness=0.65)
    return s3d.group("stem_group", solid)
