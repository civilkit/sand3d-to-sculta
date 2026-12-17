# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_boxedDrink_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_boxedDrink_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_boxedDrink_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def container():
    base = s3d.at(body(), y=0.2)
    return s3d.assembly("container", base)


def body(w=66.27, d=78.5, h=192):
    sections = [(0,46,57,8), (10,58,68,7.7), (38,65,77,3.8), (74,w,d,3.5), (128,w,d,3.6), (164,65,78,3.4), (182,58,71,5), (191,49,62,4), (h,43,56,4)]
    solid = s3d.loft("body", *[s3d.station(z=z, w=sw, d=sd, n=n) for z,sw,sd,n in sections])
    s3d.material(solid, "plastic", color="#eee7da", roughness=0.45)
    lid = s3d.at(cap(), x=13, y=-0.2, z=191)
    return s3d.group("body_group", solid, lid)


def cap(d=21, lip_d=23, h=11.1, lip_h=1.8):
    lip = s3d.cylinder("lip", d=lip_d, h=lip_h)
    top = s3d.at(s3d.cylinder("cap", d=d, h=h-lip_h+lip_h/4), z=lip_h-lip_h/4)
    s3d.join(lip, top)
    s3d.material(lip, "plastic", color="#e7e2d6", roughness=0.4)
    return s3d.group("cap_group", lip)
