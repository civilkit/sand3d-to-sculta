# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_sponge_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_sponge_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_sponge_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def curved_slab():
    placed = s3d.at(slab(), x=0, y=0, z=0)
    return s3d.assembly("curved_slab", placed)


def slab(w=70.8, d=90.9, h=27.2, waist=57.8, corner_y=38.6, rim=1.0):
    outline = s3d.poly([
        (w / 2, -corner_y),
        s3d.spline([(w / 2, -corner_y), (waist / 2, 0), (w / 2, corner_y)]),
        s3d.spline([(w / 2, corner_y), (0, d / 2), (-w / 2, corner_y)]),
        s3d.spline([(-w / 2, corner_y), (-waist / 2, 0), (-w / 2, -corner_y)]),
        s3d.spline([(-w / 2, -corner_y), (0, -d / 2), (w / 2, -corner_y)])
    ])
    solid = s3d.extrude("slab", outline, h=h)
    solid = s3d.fillet(solid, r=rim)
    s3d.material(solid, kind="rubber", color="#888888")
    return s3d.group("slab", solid)
