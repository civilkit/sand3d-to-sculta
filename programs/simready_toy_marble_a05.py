# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-toy_marble_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "toy_marble_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/toy_marble_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ball():
    placed = s3d.at(round_ball(), x=0.1071, y=-0.1275, z=0.065)
    return s3d.assembly("ball", placed)


def round_ball(diameter=35.96):
    solid = s3d.sphere("ball_surface", d=diameter)
    s3d.material(solid, kind="plastic", color="#808080", roughness=0.6)
    return s3d.group("round_ball", solid)
