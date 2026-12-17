# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_sponge_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_sponge_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_sponge_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def swept_slab():
    slab_placed = s3d.at(slab(), x=1.1, y=2.4, z=0.1)
    return s3d.assembly("swept_slab", slab_placed)


def slab(w=100.4, d=74.16, h=27, edge_r=2):
    outline = s3d.poly([
        (-w/2, -32),
        s3d.spline([(-w/2, -32), (-35, -36), (0, -29.4), (35, -36.8), (w/2, -36)]),
        (w/2, 28),
        s3d.spline([(w/2, 28), (28, 32), (0, d/2), (-28, 32), (-w/2, 29)]),
    ])
    solid = s3d.extrude("slab", outline, h=h)
    solid = s3d.fillet(solid, r=edge_r)
    s3d.material(solid, "rubber", color="#808080")
    return s3d.group("slab_group", solid)
