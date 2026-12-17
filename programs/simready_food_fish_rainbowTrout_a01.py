# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_fish_rainbowTrout_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_fish_rainbowTrout_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_fish_rainbowTrout_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def fish():
    core = s3d.at(body(), z=0)
    return s3d.assembly('fish', core)


def body(cy=35, roll=9):
    sections = [(-190,29,14),(-130,57,30),(-59,87,52),(0,102,62),(103,83,62),(150,61,45),(180,37,27),(200,3,4)]
    skin = s3d.loft('skin', *[s3d.station(z=y, w=a, d=b, x=max(0,y-103)/14) for y,a,b in sections])
    skin = s3d.at(skin, rx=-90, ry=roll, z=cy)
    mouth = s3d.loft('mouth', s3d.station(z=150,w=3,d=4), s3d.station(z=180,w=14,d=cy), s3d.station(z=200,w=14,d=cy*2))
    mouth = s3d.at(mouth, rx=-90, x=roll, z=cy)
    skin = s3d.cut(skin, mouth)
    s3d.material(skin, 'plastic', color='#87958b')
    t = s3d.at(tail(), y=-217, z=26)
    f = s3d.at(shoulder_fin(), x=62, y=-15, z=31)
    fi = s3d.transform(s3d.copy(f), mirror='x', z=5, y=-8)
    b = s3d.at(belly_fin(), x=60, y=-14, z=-2)
    r = s3d.at(rear_fin(), x=39, y=-119, z=20)
    ri = s3d.transform(s3d.copy(r), mirror='x', x=12, y=-22, z=12)
    return s3d.group('body', skin, t, f, fi, b, r, ri)


def tail(w=124, d=65, h=22, t=2):
    outline = s3d.poly([(-w/9,d/2),(w/9,d/2),s3d.spline([(w/9,d/2),(w/5,0),(w/2,-d/2)]),(0,-d*0.43),(-w/2,-d/2),s3d.spline([(-w/2,-d/2),(-w/5,0),(-w/9,d/2)])])
    fin = s3d.extrude('tail', outline, h=t)
    fin = s3d.at(fin, z=h/2, ry=9)
    s3d.material(fin, 'plastic', color='#74867d')
    return s3d.group('tail', fin)


def shoulder_fin(w=57, d=69, h=17, t=2):
    p = s3d.poly([(-w/2,d/2),s3d.spline([(-w/2,d/2),(0,d/5),(w/2,-d/4)]),(w/3,-d/2),(-w/2,-d/3)])
    fin = s3d.extrude('shoulder', p, h=t)
    fin = s3d.at(fin, z=h/2, ry=-10)
    s3d.material(fin, 'plastic', color='#74867d')
    return s3d.group('shoulder_fin', fin)


def belly_fin(w=54, d=54, h=25, t=2):
    p = s3d.poly([(-w/2,d/2),(w/2,-d/4),s3d.spline([(w/2,-d/4),(w/3,-d/2),(-w/2,-d/3)])])
    fin = s3d.extrude('belly', p, h=t)
    fin = s3d.at(fin, z=h/2, ry=24)
    s3d.material(fin, 'plastic', color='#74867d')
    return s3d.group('belly_fin', fin)


def rear_fin(w=51, d=52, h=17, t=2):
    p = s3d.poly([(-w/2,d/2),(w/2,-d/4),s3d.spline([(w/2,-d/4),(0,-d/2),(-w/2,-d/2)])])
    fin = s3d.extrude('rear', p, h=t)
    fin = s3d.at(fin, z=h/2, ry=12)
    s3d.material(fin, 'plastic', color='#74867d')
    return s3d.group('rear_fin', fin)
