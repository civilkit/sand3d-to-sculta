# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_resin_metalRepair_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_resin_metalRepair_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_resin_metalRepair_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body_placed = s3d.at(body(), z=0.125)
    return s3d.assembly("canister", body_placed)


def body(d=73, h=79.5, bottom_r=3, seam_h=0.6, seam_d=72.5, lid_z=77.5):
    shell = s3d.cylinder("body", d=d, h=lid_z-seam_h)
    shell = s3d.fillet(shell, r=bottom_r, edges="bottom")
    neck = s3d.at(s3d.cylinder("recessed_ring", d=seam_d, h=h-lid_z+seam_h), z=lid_z-seam_h-bottom_r/10)
    shell = s3d.join(shell, neck)
    s3d.material(shell, kind="plastic", color="#dedbd3")
    lid_placed = s3d.at(lid(), z=lid_z)
    return s3d.group("body_group", shell, lid_placed)


def lid(d=75.8, h=18.05, edge_r=0.8):
    cap = s3d.cylinder("lid", d=d, h=h)
    cap = s3d.fillet(cap, r=edge_r, edges="top bottom")
    s3d.material(cap, kind="plastic", color="#dedbd3")
    return s3d.group("lid_group", cap)
