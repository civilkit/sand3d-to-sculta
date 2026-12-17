# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def banana():
    body = s3d.at(banana_body(), x=0, y=0, z=0)
    return s3d.assembly('banana', body)

def banana_body(mid=15.45, squareness=2.5):
    sections = [(-90.6,-28,0.2,0.2),(-86,-22,16,13),(-70,-15,30,26),(-40,-4,31,29),(-8,0,31,30),(29,-4,33,30.89),(46,-9,32,29),(58,-13,27,24),(74,-24,10,9)]
    skin = s3d.loft('fruit', *[s3d.station(z=x, w=h, d=w, y=y, n=squareness) for x,y,w,h in sections])
    skin = s3d.at(skin, ry=90, z=mid)
    s3d.material(skin, 'plastic', color='#e8c735')
    stem = s3d.at(stalk(), x=71, y=-22, z=mid)
    return s3d.group('banana_body', skin, stem)

def stalk(length=19.5, neck=8.8, end=10, bend=-8, n=2.4):
    stem = s3d.loft('stalk', s3d.station(z=0,w=neck,d=neck,n=n), s3d.station(z=length/3,w=neck,d=neck,y=bend/2,n=n), s3d.station(z=length,w=end,d=end,y=bend,n=n))
    stem = s3d.at(stem, ry=90)
    s3d.material(stem, 'plastic', color='#9c8635')
    return s3d.group('stalk', stem)
