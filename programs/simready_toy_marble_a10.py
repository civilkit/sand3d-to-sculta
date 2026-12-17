# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-toy_marble_a10).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "toy_marble_a10" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/toy_marble_a10, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ball():
    sphere_placed = s3d.at(sphere(), x=0, y=0, z=0)
    return s3d.assembly("ball", sphere_placed)


def sphere(d=36):
    solid = s3d.sphere("sphere", d=d)
    s3d.material(solid, kind="plastic", color="#808080", roughness=0.55)
    return s3d.group("sphere_group", solid)
