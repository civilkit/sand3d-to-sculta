# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_sweetPotato_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_sweetPotato_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_sweetPotato_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def organic_body():
    body = s3d.at(curved_body(), x=-89.956, y=0, z=0.44)
    return s3d.assembly("organic_body", body)


def curved_body(w=198.3, fullness=1.85):
    sections = [(2, 14, 19, 5, 13.5), (34, 50, 47, 2, 24.5), (67, 58, 53, -1, 26.5), (99, 55, 52, -5, 26.5), (132, 48, 46, -2, 23.5), (164, 34, 32, 5, 22.5), (196, 7, 7, 15, 26.5)]
    profiles = []
    for length, width, height, bend, elevation in sections:
        profiles.append(s3d.station(z=length, w=height, d=width, x=-elevation, y=bend, n=fullness))
    solid = s3d.loft("smooth_body", *profiles)
    solid = s3d.at(solid, ry=90)
    s3d.material(solid, "plastic", color="#e6e6e6")
    return s3d.group("curved_body", solid)
