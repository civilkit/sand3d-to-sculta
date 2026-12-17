# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_bowl_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_bowl_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_bowl_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    shell = s3d.at(bowl_shell(), z=5.1)
    return s3d.assembly("bowl", shell)


def bowl_shell(w=194.7, h=64.66, well_h=5):
    profile = s3d.poly([(0, 0), (25, 0), (27.5, 6), s3d.spline([(27.5, 6), (50, 20), (75, 40), (w / 2, h)]), (88, h), s3d.spline([(88, h), (63, 37), (27, 10), (19, 6), (10, well_h)]), (0, well_h)])
    shell = s3d.revolve("bowl_shell", profile)
    s3d.material(shell, "ceramic", color="#a0a0a0")
    foot = s3d.at(circular_foot(), z=-well_h)
    return s3d.group("bowl_shell", shell, foot)


def circular_foot(d=55, h=11, wall=1.5):
    foot = s3d.revolve("circular_foot", s3d.poly([(d / 2 - wall, 5), (d / 2 - wall, 1), (d / 2 - wall / 3, 0), (d / 2 + wall / 3, h), (d / 2 - wall * 2, h)]))
    s3d.material(foot, "ceramic", color="#a0a0a0")
    return s3d.group("circular_foot", foot)
