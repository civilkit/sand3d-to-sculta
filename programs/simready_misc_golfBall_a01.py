# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_golfBall_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_golfBall_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_golfBall_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def stone():
    body = s3d.at(rounded_stone(), x=0, y=0, z=0.01)
    return s3d.assembly("stone", body)


def rounded_stone(d=42.65):
    body = s3d.sphere("stone_body", d=d)
    s3d.material(body, kind="concrete", color="#808080")
    return s3d.group("rounded_stone", body)
