# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    body = s3d.at(bowl_body(), z=0.085)
    return s3d.assembly("bowl", body)


def bowl_body(r=49.845, h=49.67, base_r=32, floor_r=31, floor_h=3.7, lip=0.85, step=0.5):
    profile = s3d.poly([(0, 0), (base_r, 0), s3d.spline([(base_r, 0), (34, 4), (40.5, 14), (46, 25), (49, 36), (r, h)]), (r-lip, h), s3d.spline([(r-lip, h), (48, 43), (45, 33), (43, 26), (33, 8), (floor_r, floor_h+step)]), (floor_r-step, floor_h+step), (floor_r-step, floor_h), (0, floor_h)])
    body = s3d.revolve("ceramic_bowl", profile)
    s3d.material(body, "ceramic", color="#b9b5ad")
    return s3d.group("bowl_body", body)
