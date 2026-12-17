# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_jar_glass_red_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_jar_glass_red_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_jar_glass_red_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def jar():
    body = s3d.at(jar_body(), x=0.98, y=0.31)
    cap = s3d.at(lid(), x=0.98, y=0.31, z=162)
    return s3d.assembly("jar", body, cap)


def jar_body(r=57.4, h=168, neck=51, foot=43, recess=7):
    outline = s3d.poly([(0,recess), s3d.spline([(0,recess),(24,5),(foot,0),(48,2),(54,8),(r,21),(r,40)]), (r,130), s3d.spline([(r,130),(56,141),(neck,151),(neck,154),(53,158),(neck,161)]), (neck,h), (0,h)])
    body = s3d.revolve("glass_jar", outline)
    s3d.material(body, "glass", color="#b5c4bc", roughness=0.22)
    return s3d.group("jar_body", body)


def lid(r=54.5, h=24.8, inset=41, groove=51.5):
    outline = s3d.poly([(0,0),(r-2,0),(r,1),(r,2),(groove,4),(groove,5),(r,8),(r-1,10),(groove,12),(groove,15),(r-1,18),(r-1,22),(r-2,h-1),(47,h),(inset,h-2),(0,h-2)])
    cap = s3d.revolve("metal_lid", outline)
    s3d.material(cap, "aluminium", color="#b8b9b7", roughness=0.35)
    return s3d.group("lid", cap)
