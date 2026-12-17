# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_cupcake_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_cupcake_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_cupcake_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cupcake():
    cup = s3d.at(folded_cup(), z=0)
    cream = s3d.at(spiral_topping(), z=31)
    return s3d.assembly("cupcake", cup, cream)


def folded_cup(w=69.7, d=68.8, h=38, base=53, sides=10, turn=18, fold=3, count=30):
    solid = s3d.loft("wrapper", s3d.at(s3d.polygon(n=sides,d=base),z=0), s3d.at(s3d.polygon(n=sides,d=w),z=h))
    solid = s3d.at(solid, rz=turn)
    tool = s3d.loft("fold", s3d.at(s3d.polygon(n=3,d=fold/10),z=-1), s3d.at(s3d.polygon(n=3,d=fold*2),z=h+1))
    tools = s3d.at(tool, on=s3d.ring(n=count,r=w/2-fold/2))
    solid = s3d.cut(solid, tools)
    s3d.material(solid, "plastic", color="#ac7350")
    return s3d.group("folded_cup", solid)


def spiral_topping(w=62, d=62, h=32, lower=13, middle=10, upper=9):
    profile = s3d.poly([(0,0),(w/2-3,0), s3d.spline([(w/2-3,0),(w/2,4),(w/2-1,8),(w/2-5,lower),(w/2-5,lower+3),(w/2-7,lower+7),(w/2-12,lower+middle),(w/2-11,lower+middle+3),(w/2-14,h-2),(w/2-20,h)]),(0,h)])
    solid = s3d.revolve("cream", profile)
    s3d.material(solid, "plastic", color="#fff0cd", roughness=0.65)
    wedge = s3d.at(chocolate_wedge(), y=3, z=23)
    return s3d.group("spiral_topping", solid, wedge)


def chocolate_wedge(w=34, d=29, h=25.1, shoulder=10, neck=16):
    lower = s3d.poly([(-20,-2),(0,-17),(14,1),(1,15)])
    middle = s3d.poly([(-14,-6),(-4,-10),(11,5),(4,13)])
    upper = s3d.poly([(-9,-9),(0,-12),(11,4),(2,16)])
    tip = s3d.poly([(-1,-14),(2,-14),(8,-3),(5,-3)])
    solid = s3d.loft("chocolate", s3d.at(lower,z=0), s3d.at(middle,z=shoulder), s3d.at(upper,z=neck), s3d.at(tip,z=h))
    s3d.material(solid, "plastic", color="#40251c", roughness=0.45)
    return s3d.group("chocolate_wedge", solid)
