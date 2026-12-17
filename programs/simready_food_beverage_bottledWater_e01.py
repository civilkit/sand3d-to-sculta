# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_bottledWater_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_bottledWater_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_bottledWater_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    return s3d.assembly("bottle", body)


def bottle_body(r=32, h=189, neck_r=14, shoulder_z=157, waist_r=29, waist_z=60, rib_start=137, rib_pitch=5.3):
    outline = [(0, 7), (9, 7), (20, 0), (24, 0), s3d.spline([(24, 0), (29, 4), (r, 11)]), (r, 44), s3d.spline([(r, 44), (waist_r, waist_z), (r, 73)]), (r, 134)]
    for i in range(4):
        z = rib_start + i * rib_pitch
        outline.append(s3d.spline([(r, z - rib_pitch / 2), (r - 1.2, z), (r, z + rib_pitch / 2)]))
    outline.extend([(r - 1, shoulder_z), (neck_r, 182), (neck_r, h), (0, h)])
    solid = s3d.revolve("bottle_shell", s3d.poly(outline))
    s3d.material(solid, kind="plastic", color="#dbeaf0")
    closure = s3d.at(cap(), z=184.1)
    return s3d.group("bottle_body", solid, closure)


def cap(d=30, h=19, edge_r=1.5, band_h=2):
    lid = s3d.cylinder("cap", d=d, h=h)
    lid = s3d.fillet(lid, r=edge_r, edges="top")
    band = s3d.cylinder("band", d=d + 0.5, h=band_h)
    lid = s3d.join(lid, band)
    s3d.material(lid, kind="plastic", color="#e8edf1")
    return s3d.group("cap", lid)
