# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_ketchup_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_ketchup_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_ketchup_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bladder():
    placed = s3d.at(body(), z=0.2)
    return s3d.assembly("bladder", placed)


def body(w=60, d=120, h=194.8, cheek=0.4, shoulder=0.22, edge=0.06, near=0.44):
    sections = []
    for z, width, depth in [(0,57,d),(18,w,118),(52,55,110),(75,52,105),(101,45,104),(137,29,111),(170,18,97),(183,9,91),(190,5,84),(h,1,64)]:
        a = width/2
        b = depth/2
        c = width*cheek
        e = width*edge
        f = depth*near
        g = depth*shoulder
        outline = s3d.spline([(0,-b),(e,-f),(c,-g),(a,0),(c,g),(e,f),(0,b),(-e,f),(-c,g),(-a,0),(-c,-g),(-e,-f)], closed=True)
        sections.append(s3d.at(outline,z=z))
    skin = s3d.loft("bladder_skin", *sections)
    s3d.material(skin,"rubber",color="#898984")
    stem = s3d.at(valve(), z=188.2)
    return s3d.group("body",skin,stem)


def valve(d=9, collar_d=12, h=16.4, collar_h=5):
    collar = s3d.cylinder("collar", d=collar_d, h=collar_h)
    stem = s3d.at(s3d.cylinder("stem", d=d, h=h-collar_h), z=collar_h-1)
    s3d.fillet(stem, r=d/3, edges="top")
    s3d.join(collar, stem)
    s3d.material(collar, "rubber", color="#666661")
    return s3d.group("valve", collar)
