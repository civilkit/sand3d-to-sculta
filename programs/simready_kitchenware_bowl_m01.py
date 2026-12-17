# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_m01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_m01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_m01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    shell = s3d.at(bowl_shell(), z=0.075)
    return s3d.assembly("bowl", shell)


def bowl_shell(r=49.29, h=50.03):
    profile = s3d.poly([(0, 3), (15, 2), (22, 0), s3d.spline([(22, 0), (21, 3), (22, 5), (29, 7), (37, 15), (39, 20)]), (r, h), s3d.spline([(r, h), (48, h), (47, 48)]), (36, 20), s3d.spline([(36, 20), (30, 13), (22, 9), (0, 8)])])
    shell = s3d.revolve("ceramic_bowl", profile)
    s3d.material(shell, "ceramic", color="#ddd9d0")
    return s3d.group("bowl_shell", shell)
