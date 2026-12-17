# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_s01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_s01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_s01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    placed = s3d.at(bowl_shell(), z=0.32)
    return s3d.assembly("bowl", placed)


def bowl_shell(r=89.85, h=50.64, floor=5, mouth=83):
    profile = s3d.poly([(0, 0), (18, 0), s3d.spline([(18, 0), (41, 5), (53, 10), (81, 32), (86, 39), (r, h)]), (mouth, h), s3d.spline([(mouth, h), (70, 32), (48, 15), (28, 7), (12, floor), (0, floor)])])
    shell = s3d.revolve("curved_bowl", profile)
    s3d.material(shell, "ceramic", color="#b8b6b1")
    return s3d.group("bowl_shell", shell)