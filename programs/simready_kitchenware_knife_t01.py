# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_t01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_t01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_t01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=-0.1, y=-66.9)
    edge = s3d.at(blade(), x=0, y=0, z=7)
    return s3d.assembly("knife", grip, edge)


def handle(mid=8.25, n=2.3, waist=25, thin=9, shift=3):
    sections = []
    for pos, width, thick, x in [(-72,22,7,0),(-69,38.5,15,0),(-59,35,14,1),(-45,32,12,2),(-25,28,11,shift),(0,26,10,shift)]:
        sections.append(s3d.station(z=pos, w=width, d=thick, x=x, y=mid, n=n))
    for pos in (20,40,57):
        sections.append(s3d.station(z=pos, w=waist, d=thin, x=shift, y=mid, n=n))
    sections.append(s3d.station(z=65, w=29, d=12, x=shift, y=mid, n=n))
    sections.append(s3d.station(z=72, w=17, d=5, x=shift, y=mid, n=n))
    grip = s3d.at(s3d.loft("grip", *sections), rx=90)
    s3d.material(grip, "plastic", color="#292b29")
    return s3d.group("handle", grip)


def blade(back=12.5, heel=-11, tip=138.7, h=2):
    outline = s3d.poly([(back,0),(back,tip),s3d.spline([(back,tip),(4,125),(-5,103),(heel,75),(heel,0)])])
    steel = s3d.extrude("steel", outline, h=h)
    s3d.material(steel, "brushed_steel", color="#b1b4b6")
    return s3d.group("blade", steel)
