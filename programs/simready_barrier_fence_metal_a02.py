# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-barrier_fence_metal_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "barrier_fence_metal_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/barrier_fence_metal_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def guardrail():
    rails_placed = s3d.at(rails(), x=499, z=317)
    post_placed = s3d.at(post(), z=28)
    post_image = s3d.transform(s3d.copy(post_placed), mirror="x", x=998)
    return s3d.assembly("guardrail", rails_placed, post_placed, post_image)


def rails(w=998, d=80, h=724):
    lower = s3d.at(s3d.cylinder("lower_rail", d=d, h=w), x=-w/2, z=d/2, ry=90)
    upper = s3d.at(s3d.copy(lower), z=h-d/2)
    s3d.material(lower, "painted_metal", color="#777b7c")
    s3d.material(upper, "painted_metal", color="#777b7c")
    return s3d.group("rails_group", lower, upper)


def post(d=79, h=1044, top_r=5):
    solid = s3d.cylinder("post", d=d, h=h)
    solid = s3d.fillet(solid, r=top_r, edges="top")
    s3d.material(solid, "painted_metal", color="#777b7c")
    base_plate_placed = s3d.at(base_plate(), z=-28)
    return s3d.group("post_group", solid, base_plate_placed)


def base_plate(w=230, d=230, h=30, corner_r=8, bolt_pitch=172, washer_d=32, washer_h=4, head_d=24, head_h=20, stud_d=14, stud_h=5):
    plate = s3d.extrude("plate", s3d.rect(w=w, d=d, r=corner_r), h=h)
    plate = s3d.fillet(plate, r=corner_r/2, edges="top")
    s3d.material(plate, "painted_metal", color="#777b7c")
    washer = s3d.cylinder("washer", d=washer_d, h=washer_h)
    head = s3d.at(s3d.extrude("bolt_head", s3d.polygon(n=6, d=head_d), h=head_h), z=washer_h/2)
    stud = s3d.at(s3d.cylinder("stud", d=stud_d, h=stud_h), z=head_h)
    bolt = s3d.join(washer, head, stud)
    s3d.material(bolt, "steel", color="#858889")
    bolts = s3d.at(bolt, on=s3d.grid(nx=2, ny=2, px=bolt_pitch, py=bolt_pitch), z=h-washer_h/2)
    return s3d.group("base_plate_group", plate, bolts)
