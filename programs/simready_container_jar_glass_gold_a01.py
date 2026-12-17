# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_jar_glass_gold_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_jar_glass_gold_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_jar_glass_gold_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def jar():
    body = s3d.at(jar_body(), x=1, y=0.8, z=0)
    return s3d.assembly("jar", body)


def jar_body(w=114.8, h=164, neck=101):
    r = w / 2
    n = neck / 2
    outline = s3d.poly([(0,7), (r-22,3), (r-14,0), (r-11,0), s3d.spline([(r-11,0),(r-5,6),(r-1,17),(r,25)]), (r,131), s3d.spline([(r,131),(r-1,140),(n+2,147),(n,151)]), (n,154), (n+2,156), (n+2,159), (n,161), (n, h), (0,h)])
    body = s3d.revolve("glass_body", outline)
    s3d.material(body, kind="glass", color="#b7c8bd", roughness=0.25)
    cap = s3d.at(lid(), x=0, y=0, z=h-1)
    return s3d.group("jar_body", body, cap)


def lid(w=109, h=23.8, recess=2):
    r = w / 2
    outline = s3d.poly([(0,0),(r-3,0),(r-1,0),(r,1),(r-1,2),(r-3,3),(r-2,5),(r,8),(r-1,10),(r-3,13),(r-2,16),(r-2,h-2),(r-4,h),(r-9,h),(r-13,h-recess),(0,h-recess)])
    cap = s3d.revolve("metal_lid", outline)
    s3d.material(cap, kind="aluminium", color="#a4a6a3", roughness=0.38)
    return s3d.group("lid", cap)