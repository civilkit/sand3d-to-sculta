# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_freshCarrot_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_freshCarrot_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_freshCarrot_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carrot():
    root = s3d.at(body(), x=0.8, y=29.5, z=0.5)
    return s3d.assembly('carrot', root)


def body(w=29, shoulder=-22, tip=102, center_y=29.5, base_z=0.5):
    sections=[]
    for y, diameter in [(-46,5),(-41,10),(-38,19),(-32,27),(shoulder,w),(-8,w),(9,28),(39,24),(61,22),(80,18),(90,14),(98,8),(tip,1)]:
        height=17-0.057*(y-shoulder)-base_z
        sections.append(s3d.station(z=center_y-y, w=diameter, d=diameter, x=0.2, y=height, n=2.2))
    solid=s3d.at(s3d.loft('root', *sections), rx=90)
    s3d.material(solid, 'plastic', color='#e87820')
    a=s3d.at(rising_blade(), x=-1.3, y=-95.5, z=16.1)
    b=s3d.at(spreading_blade(), x=-6.8, y=-96.5, z=16)
    c=s3d.at(low_blade(), x=3.2, y=-96.5, z=7.5)
    d=s3d.at(outward_blade(), x=6.2, y=-93.5, z=15.5)
    return s3d.group('body_group',solid,a,b,c,d)


def rising_blade(w=5, length=55, rise=18.7):
    solid=leaf('rising', length=length, width=w, thickness=3, dx=-6, dz=rise, bottom=0)
    return s3d.group('rising_blade_group',solid)

def leaf(name, length, width, thickness, dx, dz, bottom):
    stations=[]
    for t, scale in [(0,0.8),(0.35,1),(0.75,0.55),(1,0.03)]:
        stations.append(s3d.station(z=length*(t-0.5),w=width*scale,d=thickness*scale,x=dx*(t-0.5),y=bottom+dz*t,n=1.5))
    solid=s3d.at(s3d.loft(name,*stations),rx=90)
    s3d.material(solid,'plastic',color='#53792d')
    return solid


def spreading_blade(w=5, length=53, spread=-18.8):
    solid=leaf('spreading',length=length,width=w,thickness=3,dx=spread,dz=1,bottom=2)
    return s3d.group('spreading_blade_group',solid)


def low_blade(w=4, length=52, fall=-10):
    solid=leaf('low',length=length,width=w,thickness=3,dx=4,dz=fall,bottom=11)
    return s3d.group('low_blade_group',solid)


def outward_blade(w=4, length=49, spread=9):
    solid=leaf('outward',length=length,width=w,thickness=3,dx=spread,dz=1,bottom=2)
    return s3d.group('outward_blade_group',solid)
