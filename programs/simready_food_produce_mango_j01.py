# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_j01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_j01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_j01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def egg():
    main = s3d.at(body(), x=0, y=0, z=0)
    return s3d.assembly("egg", main)


def body(h=100.8, mid=-1, crown=50, n=2.1):
    skin = s3d.loft("body", s3d.station(z=-72.6,w=2,d=2,y=7), s3d.station(z=-58,w=63,d=55,x=4,y=2), s3d.station(z=-45,w=79,d=73,x=2,y=1), s3d.station(z=-19,w=100,d=93), s3d.station(z=-6,w=105,d=99,n=n), s3d.station(z=7,w=106,d=h,n=n), s3d.station(z=20,w=103,d=99,n=n,x=1), s3d.station(z=33,w=94,d=93,n=n,x=2,y=-1), s3d.station(z=46,w=78,d=79,n=n,x=2,y=-1), s3d.station(z=59,w=39,d=50,x=3), s3d.station(z=65,w=2,d=2,x=3,y=9))
    skin = s3d.at(skin, rx=-90, x=mid, z=crown)
    s3d.material(skin, "plastic", color="#a58b48", roughness=0.6)
    tip = s3d.at(nub(), x=-18, y=54.1, z=46.5)
    return s3d.group("body", skin, tip)


def nub(w=13, d=19.8, h=13):
    tip = s3d.loft("nub", s3d.station(z=0,w=w,d=h), s3d.station(z=d*0.6,w=w*0.46,d=h*0.46,x=-w*0.08,y=h*0.08), s3d.station(z=d*0.9,w=w*0.28,d=h*0.28,x=-w*0.15,y=h*0.08), s3d.station(z=d,w=w*0.08,d=h*0.08,x=-w*0.15,y=h*0.08))
    tip = s3d.at(tip, rx=-90, z=h/2)
    s3d.material(tip, "plastic", color="#8b7139", roughness=0.6)
    return s3d.group("nub", tip)
