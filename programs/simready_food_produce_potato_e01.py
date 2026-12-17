# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bean():
    body = s3d.at(bean_body(), x=0, y=-48.75, z=0)
    return s3d.assembly("bean", body)


def bean_body(n=1.85, tilt=25, tip=14, belly=50, front_x=-13, waist_x=-12, end_y=-15):
    body = s3d.loft("bean_body",
        s3d.station(z=0.75, w=15, d=12, x=-tip, y=-40, n=n),
        s3d.station(z=13.75, w=46, d=42, x=-tip, y=-36, n=n),
        s3d.station(z=25.75, w=55, d=49, x=front_x, y=-35, n=n),
        s3d.station(z=38.75, w=58, d=52, x=front_x, y=-31, n=n),
        s3d.station(z=51.75, w=59, d=belly, x=waist_x, y=-26, n=n),
        s3d.station(z=63.75, w=56, d=44, x=-11, y=-21, n=n),
        s3d.station(z=76.75, w=belly, d=38, x=waist_x, y=-18, n=n),
        s3d.station(z=88.75, w=39, d=33, x=-tip, y=end_y, n=n),
        s3d.station(z=101.75, w=9, d=tip, x=end_y, y=-tip, n=n))
    body = s3d.at(body, rx=-90)
    body = s3d.transform(body, ry=tilt)
    s3d.material(body, "concrete", color="#deded8")
    return s3d.group("bean_body_group", body)
