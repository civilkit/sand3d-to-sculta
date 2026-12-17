# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_system_sterilising_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_system_sterilising_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_system_sterilising_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    placed = s3d.at(bowl_shell(), x=1.019, y=-0.4963, z=0.07)
    return s3d.assembly("bowl", placed)


def bowl_shell(r=80.95, h=65.14, t=3, foot=42, centre_h=8):
    profile = s3d.poly([(0, centre_h), (33, 0), (foot, 0), s3d.spline([(foot, 0), (55, 10), (67, 26), (75, 45), (77, h-t)]), s3d.spline([(77, h-t), (r, h-t/2), (r, h), (r-t, h), (75, h)]), s3d.spline([(75, h), (73, 46), (67, 32), (56, 16), (foot-t/3, t)]), (0, centre_h+t)])
    shell = s3d.revolve("bowl_wall", profile)
    s3d.material(shell, "ceramic", color="#999999", roughness=0.3)
    return s3d.group("bowl_shell", shell)
