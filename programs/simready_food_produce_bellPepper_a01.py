# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_bellPepper_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_bellPepper_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_bellPepper_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pepper():
    fruit = s3d.at(body(), x=1.85, y=11.5)
    stalk = s3d.at(stem(), x=1, y=-38, z=7)
    return s3d.assembly('pepper', fruit, stalk)


def body(d=88.38):
    a = lobe('lower_a', x=-16, z=25, w=40, h=48, length=d*0.86, y=2)
    b = lobe('upper_a', x=-14, z=46, w=43, h=40, length=d)
    c = lobe('upper_b', x=9, z=49, w=40, h=50, length=d, tilt=15)
    e = lobe('lower_b', x=5, z=27, w=64, h=50, length=d*0.9, y=4, tilt=-20)
    fruit = s3d.join(a, b, c, e)
    s3d.material(fruit, 'glossy_plastic', color='#b52b19')
    return s3d.group('body', fruit)

def lobe(name, x, z, w, h, length, y=0, n=2.3, tilt=0):
    shift = min(37-z, 0)*0.4
    solid = s3d.loft(name,
        s3d.station(z=-length/2, w=w/20, d=h/20, y=shift, n=n),
        s3d.station(z=-length*0.43, w=w*0.5, d=h*0.5, y=shift, n=n),
        s3d.station(z=-length*0.28, w=w*0.82, d=h*0.82, y=shift, n=n),
        s3d.station(z=0, w=w, d=h, n=n),
        s3d.station(z=length*0.3, w=w*0.94, d=h*0.94, n=n),
        s3d.station(z=length*0.44, w=w*0.62, d=h*0.62, n=n),
        s3d.station(z=length/2, w=w/20, d=h/20, n=n))
    return s3d.at(solid, x=x, y=y, z=z, rx=90, ry=tilt)


def stem(w=19, d=31.7, h=34):
    stalk = s3d.loft('stalk',
        s3d.station(z=1, w=4, d=4, y=-11),
        s3d.station(z=5, w=9, d=8, y=-11),
        s3d.station(z=13, w=9, d=10, x=1, y=-6),
        s3d.station(z=21, w=10, d=12, y=2),
        s3d.station(z=26, w=16, d=16, y=9),
        s3d.station(z=30, w=w, d=14, y=13))
    lip = s3d.at(s3d.torus('collar', d=22, d_wire=3), y=13, z=26, rx=90)
    s3d.material(stalk, 'plastic', color='#48712a', roughness=0.65)
    s3d.material(lip, 'plastic', color='#395b20', roughness=0.65)
    return s3d.group('stem', stalk, lip)
