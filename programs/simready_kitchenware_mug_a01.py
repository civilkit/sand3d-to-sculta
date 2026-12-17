# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_mug_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_mug_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_mug_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def vessel():
    body = s3d.at(bowl_body(), x=0, y=0, z=0)
    return s3d.assembly("vessel", body)


def bowl_body(w=117.9, h=63.47, floor=11):
    outline = s3d.poly([(0, 0), (43, 0), s3d.spline([(43, 0), (54, 4), (w / 2, 14), (57, 29), (51, 50), (45, 60), (40, h), (38, 60), (43, 40), (48, 22), (46, 14), (37, floor)]), (0, floor)])
    body = s3d.revolve("ceramic_body", outline)
    s3d.material(body, "ceramic", color="#9a6547")
    handle = s3d.at(loop_handle(), y=-62, z=20.5)
    return s3d.group("bowl_body", body, handle)


def loop_handle(thickness=8):
    path = s3d.spline([(0, 14, 35.5), (0, 2, 37.5), (0, -7, 30.5), (0, -10, 19.5), (0, -6, 11.5), (0, 3, 6.5)])
    handle = s3d.wire("rounded_handle", path=path, d=thickness)
    s3d.material(handle, "ceramic", color="#9a6547")
    return s3d.group("loop_handle", handle)
