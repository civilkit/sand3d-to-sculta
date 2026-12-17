# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_mug_p01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_mug_p01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_mug_p01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mug():
    body = s3d.at(cup(), z=0)
    return s3d.assembly("mug", body)


def cup(d=96.03, h=120.7, wall=3, floor=6, recess=4):
    r = d / 2
    profile = s3d.poly([(r, 1), (r, h-wall/3), (r-wall/3, h), (r-wall, h-wall/3), (r-wall, floor+wall), (r-wall*2, floor), (0, floor), (0, recess), (r-wall*2, recess), (r-wall, 0), (r-wall/3, 0)])
    body = s3d.revolve("cup", profile)
    s3d.material(body, "ceramic", color="#ddddda")
    handle = s3d.at(loop_handle(), y=-67.5, z=18)
    return s3d.group("cup_group", body, handle)


def loop_handle(w=8.4, d=48, h=87, root_w=11, root_h=23, root_l=14):
    path = s3d.spline([(0, d/2-3, h-10), (0, 8, h-5), (0, -2, h-5), (0, -15, h-17), (0, -d/2+4, h/2), (0, -16, 18), (0, -5, 6), (0, 5, 6), (0, d/2-3, 16)])
    handle = s3d.wire("handle", path, d=w)
    upper = s3d.at(handle_root(w=w, root_w=root_w, root_h=root_h, length=root_l, rise=w), y=d/2-2, z=h-15, rx=90)
    lower = s3d.at(handle_root(w=w, root_w=root_w, root_h=root_h, length=root_l, rise=-w), y=d/2-2, z=17, rx=90)
    handle = s3d.join(handle, upper, lower)
    s3d.material(handle, "ceramic", color="#ddddda")
    return s3d.group("loop_handle_group", handle)


def handle_root(w, root_w, root_h, length, rise):
    return s3d.loft("root", s3d.station(z=0, w=root_w, d=root_h), s3d.station(z=length/2, w=w, d=root_h/2, y=rise/2), s3d.station(z=length, w=w, d=w, y=rise))
