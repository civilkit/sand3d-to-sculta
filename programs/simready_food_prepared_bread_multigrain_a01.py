# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bread_multigrain_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bread_multigrain_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bread_multigrain_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_block():
    block = s3d.at(domed_block(), x=1.6, y=0.3, z=0.4)
    return s3d.assembly("rounded_block", block)


def domed_block(w=172.2, d=200, h=107, seam_h=2, seam_z=28):
    sections = [(2, 115, 145, 4.2), (5, 136, 172, 4.2), (11, 155, 185, 4.2), (19, 164, 195, 4.2), (36, w, d, 3.8), (67, 154, 179, 2.9), (89, 109, 120, 2), (102, 45, 55, 2), (h, 1, 1, 2)]
    clearance = seam_h * 3
    solid = s3d.loft("rounded_crust", *[s3d.station(z=z, w=width, d=depth, n=n, x=-10 * (z / h) ** 32, y=clearance / seam_h * (z / h) ** 8) for z, width, depth, n in sections])
    outer = s3d.extrude("seam_tool", s3d.superellipse(w=w + clearance, d=d + clearance, n=3.8), h=seam_h)
    inner = s3d.extrude("seam_core", s3d.superellipse(w=w - clearance + seam_h, d=d - clearance + seam_h, n=3.8), h=clearance)
    ring = s3d.cut(outer, s3d.at(inner, z=-seam_h))
    solid = s3d.cut(solid, s3d.at(ring, z=seam_z))
    s3d.material(solid, kind="plastic", color="#a77843", roughness=0.9)
    return s3d.group("domed_block", solid)
