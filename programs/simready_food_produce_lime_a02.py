# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lime_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lime_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lime_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def egg():
    placed = s3d.at(body(), z=0.1)
    return s3d.assembly("egg", placed)


def body(w=72.65, d=56.93, h=56.83):
    skin = s3d.loft("skin",
        s3d.station(z=-w/2, w=1, d=1),
        s3d.station(z=-34, w=21, d=19),
        s3d.station(z=-28, w=36, d=36),
        s3d.station(z=-21, w=47, d=47),
        s3d.station(z=-14, w=53, d=53),
        s3d.station(z=-7, w=56, d=56),
        s3d.station(z=0, w=h, d=d),
        s3d.station(z=7, w=55, d=55),
        s3d.station(z=14, w=51, d=51),
        s3d.station(z=21, w=43, d=43),
        s3d.station(z=28, w=26, d=27),
        s3d.station(z=33, w=11, d=12),
        s3d.station(z=w/2, w=1, d=1))
    skin = s3d.at(skin, ry=90, z=h/2)
    s3d.material(skin, "plastic", color="#947047", roughness=0.8)
    return s3d.group("body_group", skin)
