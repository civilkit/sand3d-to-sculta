# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_mug_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_mug_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_mug_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl_cup():
    placed = s3d.at(bowl(), z=0)
    return s3d.assembly("bowl_cup", placed)


def bowl(w=110.4, h=63.53, t=6, b=5.5, mouth=84):
    profile = s3d.poly([(0, 0), (27, 0), s3d.spline([(27, 0), (42, 3), (51, 11), (w/2, 26), (53, 44), (46, 61), (mouth/2, h), (41, 61), (47, 44), (49, 29), (45, 13), (33, b)]), (0, b)])
    body = s3d.revolve("ceramic_bowl", profile)
    s3d.material(body, "ceramic", color="#ddd6c9")
    handle = s3d.at(loop_handle(), y=-64, z=4)
    return s3d.group("bowl", body, handle)


def loop_handle(w=10, d=38, h=52):
    path = s3d.spline([(0, 14, 5), (0, 0, 6), (0, -12, 17), (0, -14, 29), (0, -6, 41), (0, 6, h-w/2), (0, 16, 43)])
    handle = s3d.wire("rounded_handle", path=path, d=w)
    s3d.material(handle, "ceramic", color="#ddd6c9")
    return s3d.group("loop_handle", handle)