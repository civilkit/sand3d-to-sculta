# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_corn_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_corn_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_corn_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pod():
    body = s3d.at(pod_body(), x=0, y=0, z=1.2)
    return s3d.assembly("pod", body)


def pod_body(center_h=17.8, squareness=1.9):
    sections = [(-89, 1, 2), (-84, 14, 17), (-77, 25, 25), (-67, 31, 32), (-51, 34, 34), (-22, 34, 35), (2, 35, 34), (30, 33, 32), (47, 29, 28), (72, 14, 16), (90, 1, 1)]
    solid = s3d.loft("pod_skin", *[s3d.station(z=p, w=a, d=b, y=center_h, n=squareness) for p,a,b in sections])
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "plastic", color="#8b7849", roughness=0.7)
    lip = s3d.at(edge_lip(), x=0, y=0, z=0)
    return s3d.group("pod_body", solid, lip)


def edge_lip(t=1.2):
    path = s3d.spline([(-1,-87,17), (-6,-65,8), (-8,-30,3), (-8,15,3), (-9,60,6), (-6,78,10), (0,88,17), (7,78,11), (11,60,7)])
    lip = s3d.wire("lip", path=path, d=t)
    s3d.material(lip, "plastic", color="#77663f", roughness=0.7)
    return s3d.group("edge_lip", lip)
