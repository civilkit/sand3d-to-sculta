# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_v01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_v01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_v01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def banana():
    body = s3d.at(curved_body(), x=0, y=0, z=0)
    return s3d.assembly("banana", body)


def curved_body(base=0.5, tip_height=9, shoulder_height=13, turn=90, squareness=2.2, body_width=35, crown_height=32, shoulder_x=-69):
    sections = [(-89,43,1,1), (-84,44,10,7), (-78,32,5,5), (shoulder_x,12,body_width,15), (-59,1,37,28), (-38,-12,37,crown_height), (-11,-17,body_width,crown_height), (35,-4,33,27), (58,10,31,23), (67,18,23,14), (71,23,1,1)]
    profiles = [s3d.station(z=x, w=h, d=w, x=-(shoulder_height if x == shoulder_x else max(tip_height,h/2+base)), y=y, n=squareness) for x,y,w,h in sections]
    body = s3d.loft("peel", *profiles)
    body = s3d.at(body, ry=turn)
    s3d.material(body, "plastic", color="#e6c538")
    return s3d.group("curved_body", body)
