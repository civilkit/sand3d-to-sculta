# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bread_darkRye_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bread_darkRye_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bread_darkRye_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rock():
    mound = s3d.at(rock_mound(), x=0, y=0, z=0)
    return s3d.assembly("rock", mound)


def rock_mound(w=116.9, d=112.8, h=45.96, drift=-4, rear=-6, inset=0.97, foot=9, ledge=24, crest=34, crown_w=18, crown_d=11):
    stone = mound_shape(w=w, d=d, h=h, drift=drift, rear=rear, inset=inset, foot=foot, ledge=ledge, crest=crest, crown_w=crown_w, crown_d=crown_d)
    groove = s3d.wire("shoulder_groove", path=s3d.spline([(ledge,d,-foot),(ledge,crest,ledge),(crown_d,crown_w,h-foot),(0,0,h+foot)]), d=foot)
    stone = s3d.cut(stone, groove)
    s3d.material(stone, "concrete", color="#a6a39d")
    return s3d.group("rock_mound", stone)


def mound_shape(w, d, h, drift, rear, inset, foot, ledge, crest, crown_w, crown_d):
    sections = []
    for z, width, depth, x, y in [(2,101,106,2,2),(foot,w,114,0,-1),(ledge,98,96,drift,-3),(crest,74,68,drift,rear),(44,crown_w,crown_d,1,-2),(h,1,1,0,0)]:
        outline = s3d.spline([(width*px*inset,depth*py*inset) for px,py in [(-0.48,-0.25),(-0.33,-0.46),(-0.05,-0.5),(0.35,-0.36),(0.5,-0.17),(0.45,0.02),(0.5,0.21),(0.23,0.5-z/h*0.20),(-0.1,0.43),(-0.3,0.5),(-0.48,0.3)]], closed=True)
        sections.append(s3d.at(outline, x=x, y=y, z=z))
    return s3d.loft("stone", *sections)
