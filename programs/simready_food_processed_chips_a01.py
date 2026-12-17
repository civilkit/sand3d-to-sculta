# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pillow():
    cushion_placed = s3d.at(cushion(), x=-0.2, y=0.9, z=0.5)
    return s3d.assembly("pillow", cushion_placed)


def cushion(w=168.9, d=118.4, h=81.1):
    samples = [(0,93,h,0),(20,94,79,0),(43,99,70,0),(55,106,57,0),(64,110,39,0.3),(72,114,22,0.8),(80,118,3,0),(w/2,d,1,0)]
    sections = []
    for side in [-1,1]:
        rows = list(reversed(samples[1:])) if side < 0 else samples
        for x, depth, height, pinch in rows:
            q = min(x/55,1)*.04
            quarter = [(height*.5*(1-pinch),0),(height*(.466-pinch*.4),depth*.18),(height*(.4+q+pinch*.05),depth*.30),(height*(.3+q+pinch*.2),depth*.40),(height*(.17+q+pinch*.3),depth*.47),(0,depth/2)]
            half = quarter + [(-a,b) for a,b in reversed(quarter[:-1])]
            pts = half + [(a,-b) for a,b in reversed(half[1:-1])]
            profile = s3d.spline(pts, closed=True)
            sections.append(s3d.at(profile, z=side*x))
    body = s3d.loft("inflated_fabric", *sections)
    body = s3d.at(body, ry=90, z=h/2)
    s3d.material(body, "fabric", color="#ddd9ce")
    return s3d.group("cushion", body)
