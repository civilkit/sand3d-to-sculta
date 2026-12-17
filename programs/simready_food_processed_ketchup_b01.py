# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_ketchup_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_ketchup_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_ketchup_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    lid = s3d.at(cap(), z=185)
    return s3d.assembly("bottle", body, lid)


def bottle_body(n=4, round_n=2, shoulder_n=3.4):
    sections = [(0,30,61,n),(3,41,71,n),(12,44,78,n),(25,45,82,n),(45,45,84,n),(65,45,84,n),(85,45,83,n),(106,43,77,shoulder_n),(125,39,59,2.3),(146,34,43,round_n),(169,29,37,round_n),(186,27,32,round_n)]
    body = s3d.loft("bottle_body", *[s3d.station(z=z, w=w, d=d, n=squareness) for z,w,d,squareness in sections])
    s3d.material(body, kind="glass", color="#354527", roughness=0.3)
    return s3d.group("bottle_body", body)


def cap(d=29, h=17, edge=0.7, cap_z=7, n=2):
    collar = s3d.loft("collar", s3d.station(z=0,w=27,d=32,n=n), s3d.station(z=2,w=27,d=31,n=n), s3d.station(z=4,w=22,d=24,n=n), s3d.station(z=6,w=23,d=24,n=n), s3d.station(z=8,w=26,d=26,n=n))
    lid = s3d.at(s3d.cylinder("cap", d=d, h=h), z=cap_z)
    lid = s3d.fillet(lid, r=edge)
    s3d.material(lid, kind="plastic", color="#242424", roughness=0.4)
    s3d.material(collar, kind="glass", color="#354527", roughness=0.3)
    return s3d.group("cap", collar, lid)
