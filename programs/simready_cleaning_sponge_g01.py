# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_sponge_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_sponge_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_sponge_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def contoured_slab():
    placed = s3d.at(slab(), x=0, y=0, z=1.8)
    return s3d.assembly("contoured_slab", placed)


def slab(h=25.3, shoulder=1.2):
    outline = s3d.poly([(-38,-47), (23,-57), (27,-56), s3d.spline([(27,-56),(35,-33),(35,-16),(32,-5),(29,18),(36,50)]), (-1,56), (-23,57), s3d.spline([(-23,57),(-31,46),(-34,38),(-33,4),(-29,-12),(-31,-29),(-38,-47)])])
    solid = s3d.extrude("slab", outline, h=h)
    solid = s3d.fillet(solid, r=shoulder, edges="top bottom")
    s3d.material(solid, "rubber", color="#888888")
    return s3d.group("slab_group", solid)