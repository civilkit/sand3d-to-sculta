# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-toy_marble_a06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "toy_marble_a06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/toy_marble_a06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sphere_asset():
    body = s3d.at(round_body(), x=0, y=0, z=0)
    return s3d.assembly("sphere_asset", body)


def round_body(diameter=36):
    body = s3d.sphere("round_body", d=diameter)
    s3d.material(body, kind="rubber", color="#808080")
    return s3d.group("round_body_group", body)
