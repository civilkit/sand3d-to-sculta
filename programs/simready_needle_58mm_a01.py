# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-needle_58mm_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "needle_58mm_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/needle_58mm_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def curved_strip():
    band = s3d.at(arc_band(), x=0, y=0, z=0)
    return s3d.assembly("curved_strip", band)


def arc_band(h=1.2, mid=0.85):
    sections = []
    for x, y, width, thick in [(-32.54,11.45,0.02,0.02),(-27,4,1.9,0.4),(-20,-1.5,1.6,0.8),(-12,-4.8,1.3,1.15),(-3,-5.9,1.2,1.2),(9,-3.8,1.3,1.2),(19,2,1.5,1.35),(24.5,8.5,0.85,1.5)]:
        sections.append(s3d.station(z=x, w=thick, d=width, x=-mid, y=y, n=2))
    solid = s3d.loft("needle", *sections)
    solid = s3d.at(solid, ry=90)
    s3d.material(solid, kind="steel", color="#929699")
    return s3d.group("arc_band", solid)
