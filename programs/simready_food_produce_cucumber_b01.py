# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_cucumber_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_cucumber_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_cucumber_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def organic_form():
    body = s3d.at(rounded_body(), x=0, y=0, z=0)
    return s3d.assembly("organic_form", body)


def rounded_body(flatness=0.97):
    sections = [(-87.53, -4, 27, 0.2), (-85, -4, 27, 17), (-79, -5, 26, 31), (-60, -1, 26, 40), (-35, 2, 25, 40), (-10, 4, 22, 41), (30, 2, 22, 46), (50, 0, 22, 45), (65, -1, 22, 40), (79, -1, 22, 24), (81, -1, 22, 18), (82.56, -1, 22, 0.2)]
    body = s3d.loft("body", *[s3d.station(z=longitudinal, w=diameter*flatness, d=diameter, x=-height, y=lateral) for longitudinal, lateral, height, diameter in sections])
    body = s3d.at(body, ry=90)
    s3d.material(body, kind="plastic", color="#e6e6e6")
    return s3d.group("rounded_body", body)
