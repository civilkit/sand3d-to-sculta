# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    body = s3d.at(bowl_body(), x=0, y=0, z=0)
    return s3d.assembly("bowl", body)


def bowl_body(r=109.9, h=48, floor=6, base=53):
    profile = s3d.poly([(0, 0), (base, 0), s3d.spline([(59, 1), (64, 3), (81, 22), (94, 33), (102, 39), (r, 42), (r, 46), (108, h), (102, h), (96, 45), (90, 40), (65, 12), (58, floor)]), (0, floor)])
    body = s3d.revolve("bowl_shell", profile)
    s3d.material(body, "ceramic", color="#a0a0a0")
    return s3d.group("bowl_body", body)