# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_o01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_o01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_o01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def doughnut():
    base = s3d.at(dough(), x=-0.4, y=-0.3)
    return s3d.assembly("doughnut", base)


def dough(w=104.9, h=31.6, inner=42.5):
    outer = w / 2
    r = inner / 2
    mid = (outer + r) / 2
    profile = s3d.spline([(mid, 0), (outer-5, 4), (outer, h/2), (outer-4, h-5), (mid, h), (r+5, h-6), (r, h/2), (r+4, 5)], closed=True)
    body = s3d.revolve("baked_dough", profile)
    s3d.material(body, "plastic", color="#c98944", roughness=0.85)
    coat = s3d.at(icing(), z=18, rx=2)
    return s3d.group("dough", body, coat)


def icing(w=103.5, h=13, inner=47.5, t=1.2, scallops=13, dip=2):
    outer = w/2
    r = inner/2
    mid = (outer+r)/2
    profile = s3d.spline([(outer, 6), (outer-3, 10), (outer-10, h), (mid, h), (r+4, h-1), (r, 9), (r+t, 5), (mid, 4), (outer-t, 5)], closed=True)
    coat = s3d.revolve("chocolate_glaze", profile)
    cutter = s3d.sphere("edge_scallop", d=18)
    cuts = s3d.at(cutter, on=s3d.ring(n=scallops, r=outer+dip), z=6+dip-18)
    coat = s3d.cut(coat, cuts)
    s3d.material(coat, "plastic", color="#542b19", roughness=0.32)
    return s3d.group("icing", coat)
