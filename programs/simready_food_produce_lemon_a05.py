# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def oval():
    body = s3d.at(oval_body(), x=0.09, y=0.35, z=0.44)
    return s3d.assembly("oval", body)


def oval_body(h=47.98, tilt=90):
    sections = [s3d.station(z=x, w=d, d=d, x=-rise, y=abs(rise)/2) for x, d, rise in [(-40, 0.6, 2.5), (-34, 17, 1.5), (-28, 24, -0.4), (-22, 35.5, -0.4), (-11, 45, -0.4), (0, h, 0), (13, 44, 0), (23, 36, -0.4), (28, 25.5, -1.4), (34, 12.5, -1.4), (40, 0.6, -0.4)]]
    body = s3d.loft("skin", *sections)
    body = s3d.at(body, ry=tilt, z=h / 2)
    s3d.material(body, "plastic", color="#9c8546", roughness=0.8)
    return s3d.group("oval_body", body)
