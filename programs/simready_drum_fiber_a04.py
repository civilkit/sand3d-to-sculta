# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-drum_fiber_a04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "drum_fiber_a04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/drum_fiber_a04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body_placed = s3d.at(body(), x=3, y=1)
    lid_placed = s3d.at(lid(), x=3, y=1, z=618)
    return s3d.assembly("canister", body_placed, lid_placed)


def body(r=204, rim_r=210, h=625, base_h=11, shoulder_h=19, bottom=5, recess_r=195):
    skin = s3d.revolve("can_body", s3d.poly([(0, bottom), (recess_r, bottom), (rim_r-bottom*2, 0), (rim_r, 0), (rim_r, base_h), (r, shoulder_h), (r, h-bottom), (r+bottom/2, h), (0, h)]))
    s3d.material(skin, "painted_metal", color="#737b79")
    return s3d.group("body_group", skin)


def lid(r=211, h=35, lower_r=207, rim_inner=202, valley_r=187, disk_r=166, disk_h=34, valley_h=19, ring_r=179, ring_h=33):
    cap = s3d.revolve("stepped_lid", s3d.poly([(0, 0), (lower_r, 0), (lower_r, h/3), (r, h/2), (r, h), (rim_inner, h), (rim_inner, h-7), (valley_r, valley_h), (ring_r, ring_h), (ring_r-5, ring_h-4), (disk_r+3, ring_h-4), (disk_r, disk_h), (0, disk_h)]))
    s3d.material(cap, "steel", color="#969a98", roughness=0.38)
    return s3d.group("lid_group", cap)
