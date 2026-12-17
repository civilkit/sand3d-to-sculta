# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_glass_vase_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_glass_vase_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_glass_vase_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def vase():
    body = s3d.at(fluted_body(), x=0, y=0, z=0)
    return s3d.assembly("vase", body)


def fluted_body(h=203.1, wall=3.4, bottom=4, depth_ratio=0.99, neck_y=0.7):
    sizes = [(0,78), (5,80), (16,80), (47,78), (82,75), (103,72), (134,65), (149,61), (171,57), (183,59), (195,63), (h,67)]
    outer = s3d.loft("outer", *[s3d.station(z=z, w=d, d=d*depth_ratio, y=neck_y*z/h) for z,d in sizes])
    inner = s3d.loft("cavity", *[s3d.station(z=max(z,bottom), w=d-wall*2, d=d*depth_ratio-wall*2, y=neck_y*z/h) for z,d in sizes if z != 0])
    body = s3d.cut(outer, inner)
    s3d.material(body, "ceramic", color="#8b8985")
    return s3d.group("fluted_body", body)
