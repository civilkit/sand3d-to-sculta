# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-toy_marble_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "toy_marble_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/toy_marble_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ball():
    body = s3d.at(ball_body(), x=0.1071, y=-0.1275, z=0.03)
    return s3d.assembly("ball", body)


def ball_body(d=36):
    body = s3d.sphere("ball_body", d=d)
    s3d.material(body, kind="rubber", color="#808080")
    return s3d.group("ball_body", body)
