# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_orange_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_orange_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_orange_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tomato():
    fruit = s3d.at(fruit_body(), x=0.1936, y=0.2438)
    return s3d.assembly("tomato", fruit)


def fruit_body(w=53.05, d=54.17, h=37.8, crown=36.4, nub_d=4):
    levels = [(0,29), (2,35), (4,41), (6,46), (10,50), (17,53.05), (24,50), (30,43), (35,33), (crown,20), (crown-1, nub_d)]
    body = s3d.loft("fruit", *[s3d.station(z=z, w=width, d=width*d/w, n=2) for z,width in levels])
    nub = s3d.at(s3d.cone("central_nub", d=nub_d, h=h-crown+1, d2=nub_d/2), z=crown-1)
    body = s3d.join(body, nub)
    s3d.material(body, kind="plastic", color="#c83b27", roughness=0.4)
    return s3d.group("fruit_body", body)
