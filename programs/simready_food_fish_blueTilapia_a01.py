# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_fish_blueTilapia_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_fish_blueTilapia_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_fish_blueTilapia_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def flatfish():
    body_placed=s3d.at(body(),x=0,y=0,z=0)
    tail_placed = s3d.at(tail(), x=-10, y=268, z=45)
    dorsal_fin_placed = s3d.at(dorsal_fin(), x=-119, y=54, z=48.5)
    anal_fin_placed = s3d.at(anal_fin(), x=106, y=78, z=48.5)
    pectoral_fin_placed = s3d.at(pectoral_fin(), x=108, y=-36, z=58.5)
    underside_fin_placed = s3d.at(underside_fin(), x=110, y=-37, z=0.5)
    return s3d.assembly('flatfish',body_placed,tail_placed,dorsal_fin_placed,anal_fin_placed,pectoral_fin_placed,underside_fin_placed)


def body(w=186,h=100,mid=51,lip=4):
    sections=[(-240,28,35,-6),(-200,100,66,-7),(-130,w,100,-15),(-40,w+28,89,-9),(50,195,77,-4),(130,148,54,-5),(220,70,16,-12)]
    skin=s3d.loft('body',*[s3d.station(z=-y,w=width,d=thick,x=x,n=2) for y,width,thick,x in reversed(sections)])
    skin=s3d.at(skin,rx=90,z=mid)
    ridge=s3d.wire('lip',s3d.spline([(-12,-240,mid-h/8),(-15,-246,mid),(-12,-240,mid+h/8)]),d=lip)
    bump=s3d.at(s3d.sphere('snout_bump',d=lip*2),x=lip,y=-200,z=mid+h/4)
    s3d.join(skin,ridge,bump)
    s3d.material(skin,kind='rubber',color='#686b5a')
    return s3d.group('body_group',skin)


def tail(w=174,d=125,h=12):
    outline=s3d.spline([(-w/5,-d/2),(-w/4,-d/3),(-w/2,d/6),(-w/2,d/3),(-w/3,d/2),(w/3,d/2),(w/2,d/3),(w/2,d/6),(w/4,-d/3),(w/5,-d/2)],closed=True)
    fin=s3d.extrude('tail',outline,h=h/3)
    fin=s3d.at(fin,z=h/3)
    s3d.material(fin,kind='rubber',color='#656756')
    return s3d.group('tail_group',fin)


def dorsal_fin(w=114,d=371,h=5,teeth=24):
    edge=[(-23,-155),(-48,-110),(-54,-50),(-35,30),(-16,85),(-15,140),(-5,210)]
    outline=s3d.poly([(15,-d/2)]+edge+[(10,175),(62,125),(55,70),(25,0)])
    fin=s3d.extrude('dorsal',outline,h=h/2)
    s3d.material(fin,kind='rubber',color='#666958')
    return s3d.group('dorsal_fin_group',fin)


def anal_fin(w=87,d=324,h=5):
    outline=s3d.spline([(-25,-d/2),(-10,-50),(10,25),(10,85),(-8,184),(-25,155),(-60,100),(-65,50),(-35,-40)],closed=True)
    fin=s3d.extrude('anal',outline,h=h/2)
    s3d.material(fin,kind='rubber',color='#666958')
    return s3d.group('anal_fin_group',fin)


def pectoral_fin(w=134,d=128,h=43):
    fin=s3d.loft('pectoral',s3d.station(z=0,w=22,d=44,x=-30,y=-42),s3d.station(z=h/2,w=23,d=65,x=0,y=-22),s3d.station(z=h-5,w=12,d=54,x=42,y=0),s3d.station(z=h,w=2,d=5,x=w/2-1,y=33))
    s3d.material(fin,kind='rubber',color='#747663')
    return s3d.group('pectoral_fin_group',fin)


def underside_fin(w=130,d=126,h=43):
    fin=s3d.loft('underside',s3d.station(z=0,w=2,d=5,x=w/2-1,y=33),s3d.station(z=5,w=12,d=54,x=40,y=0),s3d.station(z=h/2,w=23,d=65,x=0,y=-22),s3d.station(z=h,w=22,d=44,x=-30,y=-42))
    s3d.material(fin,kind='rubber',color='#92917c')
    return s3d.group('underside_fin_group',fin)
