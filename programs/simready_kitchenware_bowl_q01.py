# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_q01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_q01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_q01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    body = s3d.at(flared_bowl(), z=0)
    return s3d.assembly("bowl", body)


def flared_bowl(r=65, h=51, t=1, base_r=11, heel_r=17, heel_z=3, shoulder_r=32, shoulder_z=10, middle_r=41, middle_z=26, upper_r=52, upper_z=40, lip_r=58, lip_z=48):
    profile = s3d.poly([(0, 0), (base_r, 0), (heel_r, heel_z), (29, 8), (shoulder_r, shoulder_z), (middle_r, middle_z), (46, 34), (upper_r, upper_z), (r, h-t), (r, h), (lip_r, h), (lip_r, lip_z), (50, 41), (42, 32), (36, 21), (30, 11), (base_r, 2), (0, t)])
    wall = s3d.revolve("bowl_wall", profile)
    s3d.material(wall, "plastic", color="#e6e6e6", roughness=0.4)
    return s3d.group("flared_bowl", wall)
