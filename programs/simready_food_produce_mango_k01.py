# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_k01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_k01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_k01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bean():
    part = s3d.at(bean_body(), x=0, y=0, z=0)
    return s3d.assembly("bean", part)


def bean_body(tip=0.1, tip_offset=6):
    sections = []
    for y, width, depth, x, z in [(-78.78, tip, tip, 7, 24), (-73, 30, 23, tip_offset, 24), (-60, 45, 35, 1, 25), (-35, 61, 46, -3, 28), (7, 76, 58, 1, 29), (28, 73, 57, 3, 30), (48, 58, 48, 2, 30), (59, 44, 38, 1, 30), (67, 24, 21, 1, 31), (70.92, tip, tip, -tip_offset, 30)]:
        sections.append(s3d.station(z=-y, w=width, d=depth, x=x, y=z))
    solid = s3d.loft("smooth_bean", *reversed(sections))
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "rubber", color="#e6e6e6")
    return s3d.group("bean_body", solid)
