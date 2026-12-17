# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_pear_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_pear_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_pear_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pear():
    body = s3d.at(pear_body(), x=0, y=0, z=0)
    return s3d.assembly("pear", body)


def pear_body(roundness=2, depth_extra=1, neck_x=-2):
    sections = []
    for y, width, height in [(-78, 3, 10), (-74, 16, 12), (-65, 21, 15), (-38, 31, 25), (-10, 43, 29), (8, 56, 31), (22, 61, 31), (37, 55, 31), (49, 35, 32), (51, 26, 32), (52.4, 1, 34)]:
        sections.append(s3d.station(z=-y, w=width, d=width+depth_extra, x=max(neck_x, (-y-65)/3) if y < 0 else 0.6, y=height, n=roundness))
    skin = s3d.loft("fruit", *reversed(sections))
    skin = s3d.at(skin, rx=90)
    s3d.material(skin, "plastic", color="#c5b34a", roughness=0.65)
    stem = s3d.at(stalk(), x=3, y=-75, z=0)
    return s3d.group("pear_body", skin, stem)


def stalk(length=21, diameter=3.2, bend=4):
    path = s3d.spline([(0, 0, bend+diameter), (length/3, -bend/2, diameter/2), (length*0.8, -bend, diameter/2), (length, -bend, diameter)])
    wood = s3d.wire("stalk", path=path, d=diameter)
    end = s3d.at(s3d.sphere("rounded_end", d=diameter), x=length, y=-bend, z=diameter/2)
    wood = s3d.join(wood, end)
    s3d.material(wood, "walnut", color="#68502d")
    return s3d.group("stalk", wood)
