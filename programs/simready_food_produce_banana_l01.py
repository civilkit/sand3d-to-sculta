# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly('banana', body)


def fruit_body(turn=90, tip_size=1, full=37, center=18):
    sections = [(-93, -27, 19, tip_size, tip_size), (-88, -23, 19, 21, 15), (-66, -9, 17, 36, 32), (-46, 1, 17, 38, 35), (-26, 7, center, full, 36), (16, 10, 19, full, full), (52, -2, center, 41, 34), (74, -17, 17, 36, 22), (81, -33, 14, 5, 5)]
    body = s3d.loft('peel', *[s3d.station(z=x, w=h, d=d, x=-z, y=y) for x,y,z,d,h in sections])
    body = s3d.at(body, ry=turn)
    s3d.material(body, 'plastic', color='#ebcb35')
    stalk = s3d.at(stem(), x=77, y=-33, z=14)
    return s3d.group('fruit_body', body, stalk)


def stem(length=27, width=5, thick=5):
    stalk = s3d.loft('stalk', s3d.station(z=0, w=width, d=thick), s3d.station(z=length*0.4, w=width, d=thick, x=4, y=-2), s3d.station(z=length*0.85, w=width*1.2, d=thick, x=8, y=-4), s3d.station(z=length, w=width*0.65, d=thick*0.6, x=10, y=-6))
    stalk = s3d.at(stalk, rx=90)
    s3d.material(stalk, 'plastic', color='#827441', roughness=0.8)
    return s3d.group('stem', stalk)
