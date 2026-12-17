# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_jar_glass_black_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_jar_glass_black_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_jar_glass_black_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def jar():
    body = s3d.at(jar_body(), x=0.75, y=0.58, z=0)
    return s3d.assembly("jar", body)


def jar_body(radius=57.4, neck=50.8, h=166, lid_z=162):
    outline = s3d.poly([(0,7), s3d.spline([(0,7),(23,5),(36,3),(43,0),(46,0),(51,5),(55,10),(radius,23),(radius,130),(56,140),(neck,151),(neck,154),(53,158),(neck,161),(neck,h)]), (0,h)])
    body = s3d.revolve("glass_jar", outline)
    s3d.material(body, "glass", color="#a5b6ad", roughness=0.25)
    cap = s3d.at(lid(), x=0, y=0, z=lid_z)
    return s3d.group("jar_body", body, cap)


def lid(r=54.5, h=24.8, inset=41, rim=46, neck=51.5, groove=52, step=3):
    outline = s3d.poly([(0,0),(neck,0),(r,0),(r,step),(groove,step),(groove,step*2),(r,step*3),(r,step*4),(groove,step*5),(groove,h-step),(groove,h-1),(groove-1,h),(rim,h),(inset,h-2),(0,h-2)])
    cap = s3d.revolve("metal_lid", outline)
    s3d.material(cap, "painted_metal", color="#777b75", roughness=0.4)
    return s3d.group("lid", cap)
