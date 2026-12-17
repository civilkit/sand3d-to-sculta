# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cube_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cube_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cube_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    body = s3d.at(box_body(), x=-3.5, y=3.1)
    return s3d.assembly("box", body)


def box_body(w=104, d=104, h=104, t=1.5, r=0.5):
    body = s3d.box("carton", w=w, d=d, h=h)
    body = s3d.fillet(body, r=r)
    inside = s3d.at(s3d.box("interior", w=w-2*t, d=d-2*t, h=h-2*t), z=t)
    body = s3d.cut(body, inside)
    s3d.material(body, kind="plastic", color="#967b52", roughness=0.85)
    return s3d.group("box_body", body)
