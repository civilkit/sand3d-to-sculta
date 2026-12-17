# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-drum_fiber_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "drum_fiber_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/drum_fiber_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body_placed = s3d.at(body(), z=8)
    bottom_rim_placed = s3d.at(bottom_rim(), z=0)
    top_lid_placed = s3d.at(top_lid(), z=869)
    return s3d.assembly("canister", body_placed, bottom_rim_placed, top_lid_placed)


def body(d=558, h=874):
    solid = s3d.cylinder("body", d=d, h=h)
    s3d.material(solid, "painted_metal", color="#777b78")
    return s3d.group("body", solid)


def bottom_rim(r=287, h=20):
    solid = s3d.revolve("rolled_base", s3d.poly([(0, 5), (271, 5), (277, 0), (285, 0), (r, 2), (r, 11), (282, 15), (279, h), (0, h)]))
    s3d.material(solid, "steel", color="#919594")
    return s3d.group("bottom_rim", solid)


def top_lid(r=289, h=36):
    rim = s3d.revolve("outer_roll", s3d.poly([(0, 0), (279, 0), (284, 2), (284, 12), (r, 19), (r, 34), (287, h), (280, h), (276, 28), (259, 19), (0, 19)]))
    disk = s3d.revolve("inset_disk", s3d.poly([(0, 18), (256, 18), (250, 31), (246, 34), (240, 30), (230, 30), (227, 34), (0, 34)]))
    solid = s3d.join(rim, disk)
    s3d.material(solid, "steel", color="#919594")
    return s3d.group("top_lid", solid)
