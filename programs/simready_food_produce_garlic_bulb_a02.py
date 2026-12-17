# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_garlic_bulb_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_garlic_bulb_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_garlic_bulb_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def garlic():
    base = s3d.at(bulb(), x=0, y=0, z=0)
    stem = s3d.at(stalk(), x=0, y=0, z=42)
    return s3d.assembly("garlic", base, stem)


def bulb(h=48, waist=21, aspect_run=200, groove=0.15):
    outline = [(-28,5,0), (-24,-13,1), (-15,-29,0), (-8,-33,0), (4,-32,0), (10,-29,0), (21,-18,0), (28,0,0), (22,15,0), (3,31,0), (-18,20,0)]
    levels = [(0.8,0.23,0), (9,0.80,-2), (14,0.92,-1), (waist,1,0), (30,0.95,1), (38,0.78,1), (44,0.50,-2), (h,0.23,-6)]
    sections = [s3d.at(s3d.spline([(x*scale*(1-seam*groove*(1-z/h)**2)+cx,y*scale*(1+(waist-z)/aspect_run)*(1-seam*groove*(1-z/h)**2)+(max(0,z-waist)*groove if x<0 and y>0 else 0)) for x,y,seam in outline], closed=True), z=z) for z,scale,cx in levels]
    body = s3d.loft("bulb", *sections)
    s3d.material(body, "ceramic", color="#e5dfcf", roughness=0.8)
    return s3d.group("bulb", body)


def stalk(h=34, turn=27):
    stem = s3d.loft("stalk", s3d.station(z=0, w=33, d=36, y=-2, n=1.7), s3d.station(z=7, w=13, d=14, x=-5, y=3, n=1.4), s3d.station(z=12, w=10, d=12, x=-3, y=3, n=1.4), s3d.station(z=18, w=9, d=11, x=-2, y=3, n=1.3), s3d.station(z=23, w=9, d=10, y=3, n=1.3), s3d.station(z=28, w=10, d=10, x=1, y=3, n=1.2), s3d.station(z=30, w=6, d=8, x=0, y=1, n=1.2), s3d.station(z=h, w=1, d=2, x=1, n=1.2))
    stem = s3d.at(stem, rz=turn)
    s3d.material(stem, "ceramic", color="#d5c8ab", roughness=0.9)
    return s3d.group("stalk", stem)
