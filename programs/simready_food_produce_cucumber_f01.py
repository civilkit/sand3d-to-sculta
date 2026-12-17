# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_cucumber_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_cucumber_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_cucumber_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_body():
    placed = s3d.at(body(), x=0, y=0, z=0)
    return s3d.assembly("rounded_body", placed)


def body(w=55.91, d=150, h=53.82):
    sections = [(-75, 0.5), (-73, 20), (-64, 45), (-54, w), (-44, 55), (-15, 53), (34, 53), (54, 46), (64, 33), (71, 6), (75, 0.5)]
    outlines = []
    for y, width in sections:
        depth = width * (h/w + max(0,y-34)/230)
        sx = width/53
        sz = depth/51
        profile = s3d.spline([(-26*sx, 3*sz), (-17*sx, 23*sz), (-3*sx, 25*sz), (18*sx, 19*sz), (27*sx, sz), (19*sx, -18*sz), (-2*sx, -25*sz), (-19*sx, -16*sz)], closed=True)
        outlines.append(s3d.at(profile, z=y))
    solid = s3d.loft("body", *outlines)
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "rubber", color="#b5ae92")
    return s3d.group("body", solid)
