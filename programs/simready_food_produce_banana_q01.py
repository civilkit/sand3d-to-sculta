# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_q01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_q01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_q01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def curved_pod():
    body = s3d.at(curved_body(), x=0, y=0, z=0)
    return s3d.assembly("curved_pod", body)


def curved_body(h=26.27, squareness=2.2, end_x=-91, end_y=44, end_w=1, end_h=2):
    sections = [(end_x, end_y, end_w, end_h), (-89,43,9,6), (-85,39,10,9), (-70,16,27,14), (-50,2,31,24), (0,-7,32,h), (49,1,31,25), (72,10,27,23), (83,16,18,15), (89,17,end_w,end_h)]
    body = s3d.loft("pod", *[s3d.station(z=x, w=t, d=w, x=-(h+t)/4, y=y, n=squareness) for x,y,w,t in sections])
    body = s3d.at(body, ry=90)
    s3d.material(body, "plastic", color="#dbbd39", roughness=0.65)
    return s3d.group("curved_body", body)
