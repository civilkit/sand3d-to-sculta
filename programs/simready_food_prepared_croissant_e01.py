# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_croissant_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_croissant_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_croissant_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def croissant():
    body = s3d.at(pastry_body(), x=0, y=1, z=2.4)
    return s3d.assembly("croissant", body)


def pastry_body(w=159.9, d=81.14, h=48.6, squareness=2, rise=1.3, center=0.35, roll=3):
    sections = [(-w/2,2,3,-3), (-74,24,15,-3), (-54,45,31,0), (-32,61,39,0), (-19,70,43,3), (1,d,h,1), (18,70,43,3), (31,58,36,0), (46,52,33,0), (60,39,25,-1), (74,27,20,0), (w/2,2,3,2)]
    body = s3d.loft("baked_dough", *[s3d.station(z=x, w=height*rise, d=depth, x=-height*center, y=bend, n=squareness) for x,depth,height,bend in sections])
    body = s3d.at(body, ry=90)
    body = s3d.intersect(body, s3d.box("flat_base", w=w*rise, d=d*rise, h=h*rise))
    body = s3d.transform(body, rx=roll)
    s3d.material(body, "plastic", color="#b77b3e", roughness=1)
    return s3d.group("pastry_body", body)
