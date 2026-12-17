# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_p01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_p01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_p01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ring():
    body = s3d.at(ring_body(), y=0.5)
    return s3d.assembly("ring", body)


def ring_body(r=51.7, h=37, crown=33, bore=14.8):
    profile = s3d.poly([(crown, 0), (41, 2), (48, 9), (r, 18), (50, 25), (47, 30), (42, 34), (crown, h), (25, 34.5), (17, 28.5), (bore, 18), (17, 9), (24, 2)])
    body = s3d.revolve("ring_body", profile)
    s3d.material(body, "rubber", color="#555555")
    return s3d.group("ring_body_group", body)
