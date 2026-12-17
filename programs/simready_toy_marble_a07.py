# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-toy_marble_a07).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "toy_marble_a07" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/toy_marble_a07, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ball():
    sphere_placed = s3d.at(sphere(), x=0.1071, y=-0.1275, z=0.065)
    return s3d.assembly("ball", sphere_placed)


def sphere(d=35.93):
    body = s3d.sphere("ball_surface", d=d)
    s3d.material(body, kind="plastic", color="#808080", roughness=0.5)
    return s3d.group("sphere_group", body)
