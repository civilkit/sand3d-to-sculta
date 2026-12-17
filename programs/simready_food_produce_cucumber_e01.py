# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_cucumber_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_cucumber_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_cucumber_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(tapered_body(), z=0.2)
    return s3d.assembly("pebble", body)


def tapered_body(w=51.5, h=52.2, length=169.7):
    sections = [(-length/2, 0.5, 17, 5), (-79, 17.5, 16.5, 5), (-60, 35, 21, 3), (-39, 45, 23, 2), (-21, 49, 25, 1), (8, w, 26, 0), (42, 49, 26, 1), (63, 43, 25.5, 4), (77, 30.5, 24.5, 5), (82, 19.5, 24, 5), (length/2, 0.5, 24, 5)]
    solid = s3d.loft("body", *[s3d.station(z=-y, w=diameter, d=diameter, x=center_x, y=center-h/2) for y, diameter, center, center_x in reversed(sections)])
    solid = s3d.at(solid, rx=90, z=h/2)
    s3d.material(solid, "plastic", color="#888680", roughness=1)
    return s3d.group("tapered_body", solid)
