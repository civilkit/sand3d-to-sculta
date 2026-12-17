# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_tomato_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_tomato_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_tomato_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tomato():
    body = s3d.at(fruit_body(), x=0.3, y=-0.6, z=0.4)
    crown = s3d.at(calyx(), x=-1, y=1, z=51.3)
    return s3d.assembly("tomato", body, crown)


def fruit_body(w=64, d=63.98, h=55.7):
    sections = []
    for z, width, depth in [(0, 7, 9), (4.6, 35, 38), (11.6, 52, 52), (21.6, 61, 61), (31.6, 64, 64), (42.6, 60, 60), (46.6, 55, 54), (51.3, 47, 44), (53.6, 32, 28), (54.2, 22, 17), (53.5, 4, 4)]:
        sections.append(s3d.station(z=z, w=width, d=depth, y=-max(0, z-h*0.7)/6, n=2.1, taper=0.1))
    body = s3d.loft("fruit", *sections)
    s3d.material(body, "glossy_plastic", color="#c93822", roughness=0.38)
    return s3d.group("fruit_body", body)


def calyx(w=32, d=31, h=4):
    blade = s3d.loft("blade", s3d.station(z=0, w=1.1, d=1.1, y=w/2), s3d.station(z=h/2, w=3.5, d=6, y=w/4), s3d.station(z=h, w=3, d=4))
    blades = s3d.at(blade, on=s3d.ring(n=5, r=0))
    s3d.material(blades, "plastic", color="#42652c", roughness=0.7)
    stalk_placed = s3d.at(stalk(), x=-1, y=1, z=1.4)
    return s3d.group("calyx", blades, stalk_placed)


def stalk(w=4.5, d=4.5, h=5):
    solid = s3d.cone("stalk", d=w, h=h, d2=w*0.8)
    s3d.material(solid, "plastic", color="#567334", roughness=0.8)
    return s3d.group("stalk", solid)
