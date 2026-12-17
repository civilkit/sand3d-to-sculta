# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_bitterMelon_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_bitterMelon_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_bitterMelon_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ridged_pod():
    body = s3d.at(ribbed_body(), x=0, y=1.9, z=0)
    return s3d.assembly("ridged_pod", body)


def ribbed_body(w=37, length=200, h=39.4):
    body = s3d.loft("pod", s3d.station(z=-length/2, w=1, d=1, y=-13), s3d.station(z=-81, w=23, d=26, x=-2, y=-18), s3d.station(z=-61, w=32, d=34, x=-2, y=-18), s3d.station(z=-25, w=35, d=34, x=-1, y=-21), s3d.station(z=7, w=w, d=35, y=-22), s3d.station(z=54, w=33, d=33, x=-1, y=-18), s3d.station(z=84, w=20, d=21, x=-1, y=-12), s3d.station(z=length/2, w=1, d=1, x=-1, y=-8))
    body = s3d.at(body, rx=-90)
    s3d.material(body, "plastic", color="#75833a", roughness=0.8)
    return s3d.group("ribbed_body", body)
