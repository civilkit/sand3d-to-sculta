# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_sugarPacket_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_sugarPacket_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_sugarPacket_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def metal_strip():
    body = s3d.at(strip_body(), x=0, y=0, z=0)
    return s3d.assembly("metal_strip", body)


def strip_body(w=12.11, length=111.2, middle_w=10, thick=6.7, center=3.4, tip_t=1):
    sections = []
    for y, width, depth, height in [(-length/2,w,tip_t,5),(-47,w,2,4.7),(-39,11,5,4),(-31,11,thick,center), (0,middle_w,6.4,center),(31,11,6,3),(39,11,5.5,3),(47,w,2,3),(length/2,w,tip_t,3)]:
        sections.append(s3d.station(z=y, w=width, d=depth, y=-height, n=2))
    body = s3d.loft("strip", *sections)
    body = s3d.at(body, rx=-90)
    s3d.material(body, "aluminium", color="#999999")
    return s3d.group("strip_body", body)
