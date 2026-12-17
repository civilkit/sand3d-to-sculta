# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_mug_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_mug_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_mug_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mug():
    cup_placed = s3d.at(cup(), z=0)
    return s3d.assembly("mug", cup_placed)


def cup(h=110.1, r=55.3, base=38, floor=7):
    profile = s3d.poly([(base, 0), s3d.spline([(base, 0), (47, 37), (54, 74), (r, 94), (53, 107), (50.5, h), (48, 108), (46, 96), (35, 12), (32, 10), (0, floor)]), (0, 4), (32, 3), (34, 0)])
    body = s3d.revolve("ceramic_cup", profile)
    s3d.material(body, "ceramic", color="#e0ded9")
    handle_placed = s3d.at(handle(), y=-67, z=25.5)
    return s3d.group("cup_group", body, handle_placed)


def handle(w=12, d=51, h=81):
    path = s3d.spline([(0, 18, 9), (0, 5, 7), (0, -10, 12), (0, -15, 23), (0, -19, 51), (0, -18, 62), (0, -9, 72), (0, 1, 73), (0, 14, 69)])
    loop = s3d.wire("handle_loop", path, d=w)
    s3d.material(loop, "ceramic", color="#e0ded9")
    return s3d.group("handle_group", loop)
