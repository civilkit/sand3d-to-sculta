# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_peach_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_peach_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_peach_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tin_can():
    body = s3d.at(can_body(), x=0.5643, y=0.2029, z=0)
    return s3d.assembly("tin_can", body)


def can_body(d=75.0, h=101.5, rim_d=75.84, rim_h=0.7, rib_depth=0.22, pitch=4.8, rib_start=7.0, ribs=17, lid_depth=0.65, ring_pitch=4.6, centre_r=20.0):
    r = d / 2
    outer = rim_d / 2
    wall = [(r, rim_h), (r, rib_start)]
    for i in range(ribs):
        z = rib_start + i * pitch
        wall.extend([(r, z), (r-rib_depth, z+pitch/4), (r, z+pitch/2), (r+rib_depth, z+3*pitch/4)])
    wall.extend([(r, rib_start+ribs*pitch), (r, h-rim_h)])
    top = [(outer, h), (outer-rim_h, h), (outer-rim_h, h-lid_depth)]
    for i in range(3):
        radius = centre_r + (3-i)*ring_pitch
        top.extend([(radius+ring_pitch/4, h-lid_depth), (radius, h-lid_depth*2), (radius-ring_pitch/4, h-lid_depth)])
    top.extend([(centre_r, h-lid_depth), (0, h-lid_depth)])
    outline = [(0, lid_depth), (r-rim_h, lid_depth), (outer, 0), (outer, rim_h)] + wall + top
    can = s3d.revolve("pressed_tin", s3d.poly(outline))
    s3d.material(can, "steel", color="#929594", roughness=0.48)
    return s3d.group("can_body", can)
