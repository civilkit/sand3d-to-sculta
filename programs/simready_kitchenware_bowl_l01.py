# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    body = s3d.at(bowl_body(), x=0.7794, y=0.519, z=7.3)
    return s3d.assembly("bowl", body)


def bowl_body(r=59.95, h=54.7, base_r=26.5, floor=3, wall=1.2):
    profile = s3d.poly([(0, 0), (base_r, 0), s3d.spline([(base_r, 0), (41, 12), (50, 24), (57, 40), (r, h)]), (r-wall, h), s3d.spline([(r-wall, h), (54, 39), (48, 26), (32, 9), (19, floor), (0, floor)])])
    body = s3d.revolve("ceramic_bowl", profile)
    s3d.material(body, "ceramic", color="#dedbd3")
    foot = s3d.at(foot_ring(), x=0, y=0, z=-7.1)
    return s3d.group("bowl_body", body, foot)


def foot_ring(r=27, h=8.8, inner=23, top_inner=20, t=1.5):
    foot = s3d.revolve("foot", s3d.poly([(r-t, 0), (r, t), (r, h), (top_inner, h), (inner, h-t), (r-t, 0)]))
    s3d.material(foot, "ceramic", color="#dedbd3")
    return s3d.group("foot_ring", foot)