# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_avocado_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_avocado_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_avocado_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(pebble_body(), x=0, y=45.6, z=0)
    return s3d.assembly("pebble", body)


def pebble_body(step=13.758, n=2.1, shoulder=7.6):
    sections = []
    data = [(16,15,1,34),(55,59,-1,38),(68,70,-1,37),(71,73,-1,37),(68,69,-2,35),(61,58,-1,33),(46,43,1,30),(12,12,4,25)]
    for i, (w,d,xc,zc) in enumerate(data):
        sections.append(s3d.station(z=i*step, w=w, d=d, x=xc, y=zc, n=1.9 if i==1 else n))
    sections.insert(1, s3d.station(z=shoulder, w=44, d=49, x=0, y=38, n=1.8))
    body = s3d.loft("stone", *sections)
    body = s3d.at(body, rx=90)
    s3d.material(body, "concrete", color="#85817b")
    return s3d.group("pebble_body", body)