# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-misc_golfBall_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "misc_golfBall_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/misc_golfBall_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ball():
    body = s3d.at(spherical_body(), x=0, y=0, z=0)
    return s3d.assembly("ball", body)


def spherical_body(d=42.7):
    body = s3d.sphere("body", d=d)
    s3d.material(body, kind="rubber", color="#808080")
    return s3d.group("spherical_body", body)
