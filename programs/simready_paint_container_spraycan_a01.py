# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_spraycan_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_spraycan_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_spraycan_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    base = s3d.at(body(), z=0.8)
    return s3d.assembly("canister", base)


def body(d=41.2, h=84, ring_d=42.12, ring_h=1.2, lip_h=1.4, recess=7.2):
    outline = s3d.poly([(0, recess), s3d.spline([(0, recess), (d/4, recess*0.8), (d*0.43, recess*0.4), (d/2, 0)]), (d/2, lip_h), (d/2, h-ring_h), (ring_d/2, h-ring_h), (ring_d/2, h), (0, h)])
    shell = s3d.revolve("body", outline)
    s3d.material(shell, kind="painted_metal", color="#777b7d")
    lid = s3d.at(cap(), z=h-ring_h)
    return s3d.group("body", shell, lid)


def cap(d=39.4, h=32, edge_r=0.8):
    solid = s3d.cylinder("cap", d=d, h=h)
    s3d.fillet(solid, r=edge_r, edges="top")
    s3d.material(solid, kind="painted_metal", color="#777b7d")
    return s3d.group("cap", solid)
