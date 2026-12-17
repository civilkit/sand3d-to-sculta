# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_supplies_brush_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_supplies_brush_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_supplies_brush_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def fragments():
    blade = s3d.at(long_blade(), x=-11.1, y=-30.9)
    wedge = s3d.at(folded_wedge(), x=-11, y=89, z=-0.1)
    oblong = s3d.at(oblong_fragment(), x=-11.1, y=125.6, z=0.9)
    return s3d.assembly("fragments", blade, wedge, oblong)


def long_blade(w=8, d=173.3, h=7, ridge=4.4):
    sections = []
    for pos, width, height, shift in [(-86.65,4,1,-1),(-70,5.5,5,-0.7),(-35,6.5,5,-0.5),(0,7.5,6,0),(30,8,7,0),(50,6,6,0),(70,3,3,0),(86.65,0.2,0.2,0)]:
        sections.append(s3d.station(z=pos, w=width, d=height, x=shift, y=-ridge, n=1.3))
    blade = s3d.at(s3d.loft("blade", *sections), rx=-90)
    s3d.material(blade, "stone" if False else "concrete", color="#858581")
    return s3d.group("long_blade", blade)


def folded_wedge(w=8.5, d=16, h=9):
    profile = s3d.poly([(-w/2,h/3),(w/4,0),(w/8,h)])
    sections = []
    for pos, scale in [(-d/2,0.65),(-d/5,1),(d/2,0.015)]:
        p = s3d.poly([(-w*scale/2,-h/3*scale),(w*scale/4,0),(w*scale/8,-h*scale)])
        sections.append(s3d.at(p, z=pos, y=-h/2*(1-scale)))
    solid = s3d.at(s3d.loft("folded_faces", *sections), rx=-90)
    s3d.material(solid, "concrete", color="#858581")
    return s3d.group("folded_wedge", solid)


def oblong_fragment(w=6.5, d=26.9, h=7):
    sections = []
    for pos, width, height, shift, elevation in [(-13.45,0.2,1,-2,3.5),(-10,6,6,0,4),(-4,6.5,7,0,3.7),(3,5.5,7,0,3.3),(9,3,5,-1,3.4),(13.45,0.2,0.2,-1,4)]:
        sections.append(s3d.station(z=pos, w=width, d=height, x=shift, y=-elevation, n=1.5))
    solid = s3d.at(s3d.loft("oblong_faces", *sections), rx=-90)
    s3d.material(solid, "concrete", color="#858581")
    return s3d.group("oblong_fragment", solid)
