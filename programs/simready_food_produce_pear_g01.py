# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_pear_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_pear_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_pear_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pear():
    body = s3d.at(fruit_body(), x=-1, y=0, z=0)
    return s3d.assembly("pear", body)


def fruit_body(end=0.5, upper=0.39, lower=0.34):
    sections = [(43.5, end, end, 31), (35, 36, 28, 30), (24, 57, 47, 29), (6, 68, 58, 29), (-10, 64, 53, 28), (-23, 48, 40, 28), (-36, 32, 29, 29), (-47, 13, 17, 30), (-50, end, end, 31)]
    profiles = []
    for y,w,h,c in sections:
        u = upper if y>0 else (upper+lower)/2
        profile = s3d.spline([(0,h/2), (lower*w,u*h), (w/2,0), (lower*w,-lower*h), (0,-h/2), (-lower*w,-lower*h), (-w/2,0), (-u*w,u*h)], closed=True)
        profiles.append(s3d.at(profile, x=-1 if y<0 else 0, y=c, z=-y))
    body = s3d.loft("pear_skin", *profiles)
    body = s3d.at(body, rx=90)
    s3d.material(body, "plastic", color="#b8a13c", roughness=0.65)
    stalk = s3d.at(stem(), x=1, y=0, z=0)
    return s3d.group("fruit_body", body, stalk)


def stem(d=2, h=31):
    path = s3d.spline([(1,-46,h), (8,-50,h), (16,-55,h), (25,-56,h), (32,-54,h), (36,-52,h+1)])
    stalk = s3d.wire("stalk", path=path, d=d)
    s3d.material(stalk, "wood" if False else "walnut", color="#665037")
    return s3d.group("stem", stalk)
