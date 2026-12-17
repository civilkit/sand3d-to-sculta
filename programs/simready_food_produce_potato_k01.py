# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_k01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_k01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_k01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pebble():
    body = s3d.at(swollen_body(), x=0, y=0, z=0)
    return s3d.assembly("pebble", body)


def swollen_body(low=-38.62, high=37.09, crown=0.23, cheek=0.4, slope=0.3, flat=0.46, rise=0.48, shoulder=0.36, inset=0.45, waist=0.13, heel=0.34, lean=0.1):
    sections = []
    for z, w, d, x, y in [(low,1,1,3,-26),(-32,46,35,2,-27),(-27,58,44,1,-27),(-7,80,59,-2,-30),(5,84,61,-3,-31),(21,78,51,-2,-32),(31,57,34,-2,-32),(high,1,1,-2,-31)]:
        profile = s3d.spline([(x-w/2,y+d*lean/2),(x-w*cheek,y-d*slope),(x-w*lean,y-d*flat),(x+w*crown,y-d*rise),(x+w*cheek,y-d*shoulder),(x+w*inset,y-d*waist),(x+w/2,y+d*waist),(x+w*heel,y+d*cheek),(x+w*crown,y+d/2),(x-w*crown,y+d*flat),(x-w*cheek,y+d*heel)], closed=True)
        sections.append(s3d.at(profile, z=z))
    body = s3d.loft("body", *sections)
    body = s3d.at(body, rx=-90)
    s3d.material(body, "ceramic", color="#e6e6e6")
    return s3d.group("swollen_body", body)
