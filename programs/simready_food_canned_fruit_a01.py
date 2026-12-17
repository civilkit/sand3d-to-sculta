# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_fruit_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_fruit_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_fruit_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tin_can():
    body = s3d.at(can_body(), x=0.7227, y=0.4703, z=0.01)
    return s3d.assembly("tin_can", body)


def can_body(d=75.83, h=100.5, rib_depth=0.25, rib_pitch=4.6, rib_start=6, rib_count=18, rim_h=0.7):
    r = d / 2
    outline = [(0, 0), (r, 0), (r, rim_h), (r-rib_depth, rim_h)]
    for i in range(rib_count):
        z = rib_start + i * rib_pitch
        outline.extend([(r-rib_depth,z), (r-rib_depth*2,z+rib_pitch/4), (r-rib_depth*2,z+rib_pitch/2), (r-rib_depth,z+rib_pitch*3/4)])
    outline.extend([(r-rib_depth,h), (0,h)])
    body = s3d.revolve("ribbed_tin", s3d.poly(outline))
    s3d.material(body, "steel", color="#969998", roughness=0.38)
    top = s3d.at(lid(), z=h-1.5)
    return s3d.group("can_body", body, top)


def lid(d=75.83, h=2.5, rim_w=1, ring_pitch=4.6, ring_depth=0.4, ring_count=4):
    r = d / 2
    outline = [(0,0), (r,0), (r,h), (r-rim_w,h)]
    for i in range(ring_count):
        radius = r-rim_w-i*ring_pitch
        outline.extend([(radius,h-ring_depth), (radius-ring_pitch/2,h-ring_depth*2), (radius-ring_pitch,h-ring_depth)])
    outline.extend([(0,h-ring_depth)])
    top = s3d.revolve("pressed_lid", s3d.poly(outline))
    s3d.material(top, "steel", color="#969998", roughness=0.38)
    return s3d.group("lid", top)
