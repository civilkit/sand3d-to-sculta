# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_lubricant_antiSeize_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_lubricant_antiSeize_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_lubricant_antiSeize_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    return s3d.assembly("bottle", body)


def bottle_body(r=43, rim=45, neck=22, h=115, foot=3, shoulder=95):
    profile = s3d.poly([(0, foot), (29, foot), (40, 0), (r, 0), (rim, 2), (rim, 4), (r, 10), (r, 89), (r-0.5, 90), (rim, shoulder), (44, 98), (41, 101), (neck, 104), (neck, h), (0, h)])
    body = s3d.revolve("body", profile)
    s3d.material(body, "painted_metal", color="#60664b")
    cap = s3d.at(screw_cap(), z=106)
    return s3d.group("bottle_body", body, cap)


def screw_cap(r=25, neck=22, h=19.8, groove=1):
    profile = s3d.poly([(0, 0), (neck, 0), (24, 1), (24, 4), (neck, 7), (24, 9), (23, 11), (23, 15), (r, 16), (r, 18), (24, h), (15, h), (14, h-groove), (12, h-groove), (11, h), (0, h)])
    cap = s3d.revolve("cap", profile)
    s3d.material(cap, "plastic", color="#292b27")
    return s3d.group("screw_cap", cap)