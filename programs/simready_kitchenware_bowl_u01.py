# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_u01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_u01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_u01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    shell = s3d.at(bowl_shell(), x=0, y=0, z=0)
    return s3d.assembly("bowl", shell)


def bowl_shell(r=76.85, h=74.94, foot_r=24, inner_floor=5, rim_t=1.5):
    profile = s3d.poly([(0, 0), (foot_r, 0), (foot_r, 3), s3d.spline([(foot_r, 3), (39, 9), (61, 29), (74, 56), (r, h)]), (r-rim_t, h), s3d.spline([(r-rim_t, h), (72, 57), (57, 28), (38, 11), (19, inner_floor)]), (0, inner_floor)])
    shell = s3d.revolve("bowl_wall", profile)
    s3d.material(shell, "ceramic", color="#b0b0b0")
    return s3d.group("bowl_shell", shell)