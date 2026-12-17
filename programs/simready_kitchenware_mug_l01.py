# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_mug_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_mug_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_mug_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cup():
    body = s3d.at(cup_body(), x=0, y=0, z=0)
    return s3d.assembly("cup", body)


def cup_body(h=75.01, base_r=44, belly_r=61.65, inner_r=52, floor=4):
    profile = s3d.poly([(0, 0), (base_r, 0), s3d.spline([(base_r, 0), (57, 8), (belly_r, 25), (59, 48), (53, 70), (48, h), (44, 72)]), (inner_r, 10), s3d.spline([(inner_r, 10), (51, 7), (49, 5), (46, floor)]), (0, floor)])
    body = s3d.revolve("ceramic_body", profile)
    s3d.material(body, "ceramic", color="#b8b4ab")
    handle = s3d.at(loop_handle(), y=-73, z=9.5)
    return s3d.group("cup_body", body, handle)


def loop_handle(thickness=8, base=9.5, center_y=-73):
    path = s3d.spline([(0, -56-center_y, 66-base), (0, -76-center_y, 69-base), (0, -87-center_y, 64-base), (0, -91-center_y, 53-base), (0, -87-center_y, 39-base), (0, -75-center_y, 23-base), (0, -66-center_y, 15-base), (0, -57-center_y, 13-base)])
    handle = s3d.wire("rounded_handle", path, d=thickness)
    s3d.material(handle, "ceramic", color="#b8b4ab")
    return s3d.group("loop_handle", handle)