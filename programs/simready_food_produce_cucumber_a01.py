# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_cucumber_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_cucumber_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_cucumber_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def wrapped_roll():
    body_placed = s3d.at(body(), y=12, z=0.2)
    return s3d.assembly("wrapped_roll", body_placed)


def body(h=48.8):
    sections = [(-73, 5, 0, -2), (-68, 21, -1, 2), (-62, 32, -1, 1), (-51, 42, 1, 1), (-40, 46, 0, 2), (-18, 48, -1, 2), (16, 48, -2, 1), (38, 49, -2, -1), (49, 47, -2, -1), (60, 40, -1, -2), (71, 17, -4, -4), (73, 1, 0, -4)]
    skin = s3d.loft("wrapper", *[s3d.station(z=y, w=w+delta, d=w, y=-x, x=3 if y>65 else (0.5 if -20<y<40 else 0), n=1.9, taper=0.15) for y, w, delta, x in sections])
    skin = s3d.at(skin, rx=-90, ry=90, z=h/2)
    s3d.material(skin, "plastic", color="#b88958", roughness=0.7)
    tail = s3d.at(gathered_tail(), x=-6, y=-83.5, z=11.3)
    return s3d.group("body_group", skin, tail)


def gathered_tail(w=24, d=26.9, h=23, t=1.2):
    neck = s3d.loft("gather", s3d.station(z=0, w=5, d=5, x=4, y=5), s3d.station(z=7, w=7, d=7, y=2), s3d.station(z=13, w=18, d=13, x=-1), s3d.station(z=18, w=10, d=5, x=-3))
    neck = s3d.at(neck, rx=90, y=d/2, z=h/3)
    tip = s3d.loft("rising_tip", s3d.station(z=h/3, w=8, d=7, x=-5, y=-4), s3d.station(z=h*0.7, w=4, d=t, x=-8, y=-10), s3d.station(z=h, w=t, d=t, x=-7, y=-12))
    flap = s3d.loft("flared_tip", s3d.station(z=h/3, w=8, d=7, x=-5, y=-4), s3d.station(z=h/2, w=w/2, d=3, x=2, y=-5), s3d.station(z=h*0.6, w=t, d=t, x=9, y=-4))
    for piece in (neck, tip, flap):
        s3d.material(piece, "plastic", color="#b88958")
    return s3d.group("gathered_tail_group", neck, tip, flap)
