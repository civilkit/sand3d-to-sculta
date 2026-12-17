# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_jar_green_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_jar_green_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_jar_green_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tin():
    body_placed = s3d.at(body(), z=0.4)
    lid_placed = s3d.at(lid(), z=62.4)
    return s3d.assembly("tin", body_placed, lid_placed)


def body(d=94, h=64, bead=1.2, neck_d=92):
    r = d / 2
    nr = neck_d / 2
    skin = s3d.revolve("can", s3d.poly([(0, 0), (r-2, 0), (r-0.3, bead), (r, 3), (r, 48), (nr, 57), (nr, h-2), (r, h), (0, h)]))
    s3d.material(skin, "painted_metal", color="#858782", roughness=0.38)
    return s3d.group("body_group", skin)


def lid(d=96.93, h=14.85, neck_d=94, groove_r=36, groove_depth=1.15, rim_w=1):
    r = d / 2
    nr = neck_d / 2
    cap = s3d.revolve("lid", s3d.poly([(0, 0), (nr, 0), (nr, 2), (r-0.5, 2.6), (r, 5), (r, h-rim_w), (r-rim_w, h), (groove_r+4, h), (groove_r+1, h-groove_depth), (groove_r-1, h-groove_depth), (groove_r-4, h), (0, h)]))
    s3d.material(cap, "painted_metal", color="#858782", roughness=0.38)
    return s3d.group("lid_group", cap)
