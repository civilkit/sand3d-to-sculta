# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_toy_pongPaddle_ball_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_toy_pongPaddle_ball_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_toy_pongPaddle_ball_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ball():
    placed = s3d.at(sphere(), x=0, y=0, z=0)
    return s3d.assembly("ball", placed)


def sphere(diameter=38.04):
    solid = s3d.sphere("ball_surface", d=diameter)
    s3d.material(solid, kind="plastic", color="#808080", roughness=0.55)
    return s3d.group("sphere_group", solid)
