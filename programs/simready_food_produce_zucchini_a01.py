# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_zucchini_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_zucchini_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_zucchini_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def zucchini():
    fruit = s3d.at(body(), x=-17.8, y=4)
    return s3d.assembly("zucchini", fruit)


def body(w=51, end_a=-95.5, end_b=95.5):
    sections = [(end_a, 1, 29, -2), (-89, 25, 29, -2), (-74, 46, 28, -1), (-51, w, 26, 0), (-20, 48, 23, 1), (26, 40, 20, -1), (70, 35, 20, 0), (87, 27, 22, 3), (end_b, 10, 24, 5)]
    skin = s3d.loft("skin", *[s3d.station(z=y, w=diam, d=diam, x=x, y=-height) for y, diam, height, x in sections])
    skin = s3d.at(skin, rx=-90)
    s3d.material(skin, "plastic", color="#345724", roughness=0.55)
    cap = s3d.at(blossom_cap(), x=6.3, y=98.5, z=13)
    return s3d.group("body_group", skin, cap)


def blossom_cap(w=23, d=22.2, h=24, lobe_w=7, lobe_h=17):
    core = s3d.at(s3d.sphere("core", d=d/1.5), z=h/6)
    petal = s3d.loft("lobe", s3d.station(z=0, w=lobe_w, d=lobe_w), s3d.station(z=lobe_h/2, w=lobe_w, d=lobe_w), s3d.station(z=lobe_h, w=1, d=1))
    petals = s3d.at(petal, on=s3d.ring(n=5, r=w/4), rx=20, z=h/5)
    cap = s3d.join(core, petals)
    cap = s3d.at(cap, rx=-90, z=h/2, y=-d/2)
    s3d.material(cap, "plastic", color="#737044", roughness=0.8)
    return s3d.group("blossom_cap_group", cap)
