# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_apple_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_apple_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_apple_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def apple():
    fruit_placed = s3d.at(fruit(), x=0.073, y=-1.283, z=0)
    return s3d.assembly("apple", fruit_placed)


def fruit(h=60, radial=0.99):
    bottom = [(0,8),(8,6),(17,1),(22,1)]
    outer = [(29,7),(33,13),(36,22),(37,30),(36,38),(33,47),(26,56)]
    top = [(20,h),(16,59),(10,55),(3,50),(0,49)]
    points = [(r*radial,z) for r,z in bottom+outer+top]
    outline = s3d.poly([points[0],s3d.spline(points)])
    skin = s3d.revolve("skin", outline)
    s3d.material(skin, kind="glossy_plastic", color="#aa2320", roughness=0.3)
    stem_placed = s3d.at(stem(), x=-0.073, y=1.283, z=48)
    return s3d.group("fruit_group", skin, stem_placed)


def stem(h=22.3, base=4, tip=2.5):
    stalk = s3d.loft("stalk", s3d.station(z=0,w=base,d=base,y=0), s3d.station(z=6,w=3.4,d=3,y=2), s3d.station(z=12,w=3,d=3,y=2), s3d.station(z=17,w=tip,d=tip,y=0), s3d.station(z=h,w=tip,d=tip,y=-3))
    s3d.material(stalk, kind="wood" if False else "walnut", color="#684329")
    return s3d.group("stem_group", stalk)
