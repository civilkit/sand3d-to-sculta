# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_fish_steelheadSalmon_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_fish_steelheadSalmon_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_fish_steelheadSalmon_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def salmon():
    placed = s3d.at(body(), z=6)
    return s3d.assembly('salmon', placed)


def body(w=180, h=112, tilt=10, zc=57):
    sections = [(-335,58,27),(-290,69,34),(-210,107,57),(-125,148,87),(0,w,h),(110,172,114),(185,146,108),(255,110,83),(315,64,52),(352,22,22)]
    skin = s3d.loft('body', *[s3d.station(z=y, w=b, d=c, n=2) for y,b,c in sections])
    skin = s3d.at(skin, rx=-90, ry=tilt, z=zc)
    mouth = s3d.at(s3d.extrude('mouth', s3d.ellipse(w=27, d=130), h=h*2), x=12, y=350, z=-h/2)
    skin = s3d.cut(skin, mouth)
    s3d.material(skin, 'glossy_plastic', color='#718c8a', roughness=0.38)
    tail = s3d.at(tail_fin(), y=-378, z=40.5)
    dorsal = s3d.at(dorsal_fin(), x=-114, y=-27, z=65)
    pectoral = s3d.at(pectoral_fin(), x=110, y=-27, z=56)
    pelvic = s3d.at(pelvic_fin(), x=101, y=-35, z=-5)
    anal = s3d.at(anal_fin(), x=76, y=-211, z=33)
    adipose = s3d.at(adipose_fin(), x=-48, y=-238, z=63)
    return s3d.group('body_group', skin, tail, dorsal, pectoral, pelvic, anal, adipose)


def tail_fin(w=220, d=131, h=39, t=3):
    outline=s3d.poly([(0,d/2),s3d.spline([(0,d/2),(-w*.12,d*.22),(-w/2,-d/2)]),s3d.spline([(-w/2,-d/2),(0,-d*.33),(w/2,-d/2)]),s3d.spline([(w/2,-d/2),(w*.12,d*.22),(0,d/2)])])
    fin=s3d.extrude('tail', outline, h=t)
    fin=s3d.at(fin, ry=9, z=h/2)
    s3d.material(fin,'plastic',color='#647c78')
    return s3d.group('tail_fin_group',fin)


def dorsal_fin(w=100, d=112, h=32, t=3):
    p=s3d.poly([(w/2,d/2),(-w/2,-d*.14),(w*.28,-d/2),(w/2,d/2)])
    fin=s3d.at(s3d.extrude('dorsal',p,h=t),ry=9,z=h/2)
    s3d.material(fin,'plastic',color='#647c78')
    return s3d.group('dorsal_fin_group',fin)


def pectoral_fin(w=95,d=94,h=24,t=3):
    p=s3d.poly([(-w/2,d/2),s3d.spline([(-w/2,d/2),(w*.2,0),(w/2,-d*.3)]),s3d.spline([(w/2,-d*.3),(0,-d/2),(-w/2,-d/2)]),(-w/2,d/2)])
    fin=s3d.at(s3d.extrude('side_fin',p,h=t),ry=-7,z=h/2)
    s3d.material(fin,'plastic',color='#647c78')
    return s3d.group('pectoral_fin_group',fin)


def pelvic_fin(w=83,d=78,h=46,t=3):
    p=s3d.poly([(-w/2,d/2),(w/2,-d*.25),s3d.spline([(w/2,-d*.25),(0,-d/2),(-w/2,-d*.3)]),(-w/2,d/2)])
    fin=s3d.at(s3d.extrude('lower_fin',p,h=t),ry=29,z=h/2)
    s3d.material(fin,'plastic',color='#647c78')
    return s3d.group('pelvic_fin_group',fin)


def anal_fin(w=79,d=105,h=24,t=3):
    p=s3d.poly([(-w/2,d/2),(w/2,-d*.22),(-w*.3,-d/2),(-w/2,d/2)])
    fin=s3d.at(s3d.extrude('anal',p,h=t),ry=17,z=h/2)
    s3d.material(fin,'plastic',color='#647c78')
    return s3d.group('anal_fin_group',fin)


def adipose_fin(w=48,d=72,h=22,t=3):
    p=s3d.poly([(w/2,d/2),s3d.spline([(w/2,d/2),(-w*.35,0),(-w/2,-d*.35),(0,-d/2)]),(w/2,-d/2),(w/2,d/2)])
    fin=s3d.at(s3d.extrude('adipose',p,h=t),ry=9,z=h/2)
    s3d.material(fin,'plastic',color='#647c78')
    return s3d.group('adipose_fin_group',fin)