# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_jar_glass_red_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_jar_glass_red_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_jar_glass_red_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def jar():
    body = s3d.at(jar_body(), z=0)
    cap = s3d.at(lid(), y=-146.3, z=0)
    return s3d.assembly("jar", body, cap)


def jar_body(r=57.4, h=184, t=3.5, neck=51, mouth=47, foot=44, base=7, low=25, shoulder=134, neck_z=153, ring_z=159, upper_ring=173):
    profile = [(0, base), (foot, 0), (r-4, base), (r, low), (r, shoulder), (r-1, shoulder+6), (neck, neck_z), (neck+2, ring_z), (neck, ring_z+3), (neck, upper_ring-3), (neck+2, upper_ring), (neck, upper_ring+3), (neck, h-1), (mouth+1, h), (mouth, h-3), (mouth, neck_z), (r-t-1, shoulder+5), (r-t, shoulder), (r-t, low), (r-t-2, low-12), (foot+3, base-1), (0, base+3)]
    body = s3d.revolve("jar_wall", profile=profile)
    s3d.material(body, kind="plastic", color="#dedbd1")
    return s3d.group("jar_body", body)


def lid(r=55, h=24, t=1.2, floor=2, inset=4, band=11):
    profile = [(0, floor-t), (r-inset-2, floor-t), (r-inset, 0), (r-2, 0), (r-1, floor), (r-2, band), (r, band+5), (r-2, h-3), (r, h-t), (r-t, h), (r-2-t, h-3), (r-t, band+5), (r-2-t, band), (r-1-t, floor+2), (r-inset, floor+1), (r-inset-2, floor), (0, floor)]
    cap = s3d.revolve("lid_cup", profile=profile)
    s3d.material(cap, kind="plastic", color="#dedbd1")
    return s3d.group("lid", cap)
