# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_squash_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_squash_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_squash_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bolster():
    part = s3d.at(rounded_body(), x=0, y=0, z=0)
    return s3d.assembly("bolster", part)


def rounded_body(end_ring=16, groove=8):
    body = s3d.loft("body", section(-66.9, 1, 23), section(-62, 28, 23), section(-53, 44, 23), section(-37, 49, 24), section(-16, 48, 25), section(1, 49, 26), section(26, 54, 28), section(43, 58.5, 29), section(58, 52, 29), section(67, 30, 27), section(69.2, 1, 23))
    body = s3d.at(body, rx=-90)
    hollow = s3d.at(s3d.torus("end_hollow", d=end_ring, d_wire=groove), y=-65+groove/2, z=23, rx=90)
    other = s3d.at(s3d.copy(hollow), y=70+groove/2, z=26)
    body = s3d.cut(body, hollow, other)
    s3d.material(body, "rubber", color="#b6a17e")
    return s3d.group("rounded_body", body)


def section(y, diameter, height):
    return s3d.station(z=y, w=diameter, d=diameter, y=-height)
