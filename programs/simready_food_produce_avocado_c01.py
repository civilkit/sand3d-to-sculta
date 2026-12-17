# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_avocado_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_avocado_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_avocado_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pear():
    body = s3d.at(pear_body(), x=-3.8, y=0, z=0)
    return s3d.assembly("pear", body)


def pear_body(low=-42.667, high=44.093, n=1.95, sections=((-41,18,18,34),(-36,32,34,34),(-25,48,51,33),(-10,56.5,59.5,31.5),(7,54,57,28.5),(21,43,47,23.5),(35,31,32,18),(41,20,19,17))):
    stations = [s3d.station(z=low, w=n/n, d=n/n, y=-sections[0][-1], n=n)]
    for y, w, d, height in sections:
        stations.append(s3d.station(z=y, w=w, d=d, y=-height, n=n))
    stations.append(s3d.station(z=high, w=n/n, d=n/n, y=-sections[-1][-1], n=n))
    body = s3d.at(s3d.loft("pear_skin", *stations), rx=-90)
    s3d.material(body, kind="plastic", color="#e6e6e6", roughness=n/n)
    return s3d.group("pear_body", body)
