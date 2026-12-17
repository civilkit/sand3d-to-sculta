# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_potato_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_potato_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_potato_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def potato():
    placed = s3d.at(tuber(), x=1.655, y=0, z=0.055)
    return s3d.assembly("potato", placed)


def tuber(w=103.5, center=1.655, main_h=34, main_d=46, mid_z=17, crown_z=18, bow=2, tip=0.1, low_z=15, shoulder_z=16, flank_d=44):
    sections = [s3d.station(z=-w/2, w=tip, d=tip, x=-low_z)]
    for along, width, height, cy, cz in [(-49,10,10,1,low_z),(-44,27,23,0,low_z),(-39,34,27,0,low_z),(-29,39,32,0,shoulder_z),(-8,main_d,main_h,bow,mid_z),(2,main_d,main_h,bow,crown_z),(12,flank_d,35,bow,crown_z),(32,37,32,1,mid_z),(42,31,28,1,shoulder_z),(48,23,20,0,shoulder_z),(52,12,9,0,mid_z)]:
        sections.append(s3d.station(z=along-center, w=height, d=width, x=-cz, y=cy))
    sections.append(s3d.station(z=w/2, w=tip, d=tip, x=-mid_z))
    solid = s3d.loft("tuber", *sections)
    solid = s3d.at(solid, ry=90)
    s3d.material(solid, "plastic", color="#967449")
    return s3d.group("tuber", solid)
