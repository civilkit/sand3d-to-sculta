# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_golfBall_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_golfBall_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_golfBall_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_stone():
    placed = s3d.at(stone(), x=0, y=0, z=0)
    return s3d.assembly("rounded_stone", placed)


def stone(d=42.7):
    mass = s3d.sphere("stone", d=d)
    s3d.material(mass, kind="concrete", color="#808080")
    return s3d.group("stone_group", mass)
