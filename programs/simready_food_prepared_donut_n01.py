# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def doughnut():
    ring = s3d.at(dough_ring(), x=0, y=0, z=0)
    return s3d.assembly("doughnut", ring)


def dough_ring(radius=52.4, height=39.08, hole_radius=16):
    profile = s3d.spline([(radius,21), (48,32), (34,height), (23,34), (hole_radius,24), (18.5,18), (21,9), (28,2.5), (35,0.7), (46,5.5), (51,13)], closed=True)
    ring = s3d.revolve("dough", profile)
    s3d.material(ring, "rubber", color="#b78a50", roughness=0.8)
    return s3d.group("dough_ring", ring)
