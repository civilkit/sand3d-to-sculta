# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_avocado_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_avocado_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_avocado_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def stone():
    part = s3d.at(rounded_stone(), x=1, y=-52.3, z=38)
    return s3d.assembly("stone", part)


def rounded_stone(length=97.93, center_h=38, end_offset=52.3, n=2.1, lean=0.055, taper=-0.05):
    sections = [s3d.station(z=0, w=2, d=2, x=-end_offset*end_offset*lean/center_h, n=n)]
    for y, w, d, z in [(-49,20,18,25),(-42,38,34,27),(-29,55,55,31),(-12,67,70,36),(1,70,74,38),(24,63,66,40),(37,39,46,40),(43,23,26,38)]:
        sections.append(s3d.station(z=y+end_offset, w=w, d=d, x=-min(0,y)*min(0,y)*lean/center_h, y=center_h-z, n=n, taper=taper))
    sections.append(s3d.station(z=length, w=2, d=2, n=n))
    solid = s3d.at(s3d.loft("stone", *sections), rx=-90)
    s3d.material(solid, "concrete", color="#99958c")
    return s3d.group("rounded_stone", solid)
